from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.shortcuts import render, get_object_or_404
from django.db.models import Q

from .forms import ToolForm
from .models import Tool, ToolImage, Category

def home(request):
    tools = Tool.objects.filter(
        status='active',
        is_available=True
    ).select_related('owner', 'category')

    # Get search values
    search_query = request.GET.get('search', '')
    category_id = request.GET.get('category', '')
    location_query = request.GET.get('location', '')
    listing_type = request.GET.get('listing_type', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')

    price_error = ''

    # Filter by title
    if search_query:
        tools = tools.filter(title__icontains=search_query)

    # Filter by category
    if category_id:
        tools = tools.filter(category_id=category_id)

    # Filter by location
    if location_query:
        tools = tools.filter(location__icontains=location_query)

    # Filter by listing type
    if listing_type:
        tools = tools.filter(listing_type=listing_type)

    # Validate prices
    min_value = None
    max_value = None

    try:
        if min_price:
            min_value = int(min_price)
            if min_value < 0:
                raise ValueError
    except ValueError:
        price_error = 'Enter a valid non-negative minimum price.'
        min_value = None

    try:
        if max_price:
            max_value = int(max_price)
            if max_value < 0:
                raise ValueError
    except ValueError:
        price_error = 'Enter a valid non-negative maximum price.'
        max_value = None

    # Check price range
    if (
        min_value is not None
        and max_value is not None
        and min_value > max_value
    ):
        price_error = 'Minimum price cannot exceed maximum price.'
        min_value = None
        max_value = None

    # Apply price filtering
    if not price_error and (min_value is not None or max_value is not None):

        if listing_type == 'paid_rental':
            price_filter = Q()

            if min_value is not None:
                price_filter &= Q(rental_price__gte=min_value)

            if max_value is not None:
                price_filter &= Q(rental_price__lte=max_value)

            tools = tools.filter(price_filter)

        elif listing_type == 'sale':
            price_filter = Q()

            if min_value is not None:
                price_filter &= Q(sale_price__gte=min_value)

            if max_value is not None:
                price_filter &= Q(sale_price__lte=max_value)

            tools = tools.filter(price_filter)

        elif not listing_type:
            rental_filter = Q(listing_type='paid_rental')
            sale_filter = Q(listing_type='sale')

            if min_value is not None:
                rental_filter &= Q(rental_price__gte=min_value)
                sale_filter &= Q(sale_price__gte=min_value)

            if max_value is not None:
                rental_filter &= Q(rental_price__lte=max_value)
                sale_filter &= Q(sale_price__lte=max_value)

            tools = tools.filter(rental_filter | sale_filter)

    context = {
        'tools': tools,
        'search_query': search_query,
        'categories': Category.objects.all(),
        'selected_category': category_id,
        'location_query': location_query,
        'listing_type': listing_type,
        'min_price': min_price,
        'max_price': max_price,
        'price_error': price_error,
    }

    return render(request, 'tools/home.html', context)

    
def tool_detail(request, tool_id):
    tool = get_object_or_404(
        Tool.objects.select_related('owner', 'category'),
        id=tool_id,
        status='active'
    )

    context = {
        'tool': tool
    }

    return render(request, 'tools/detail.html', context)
@login_required
def add_tool(request):
    if request.method == 'POST':
        form = ToolForm(request.POST)

        if form.is_valid():
            tool = form.save(commit=False)
            tool.owner = request.user
            tool.status = 'active'
            tool.save()

            uploaded_images = request.FILES.getlist('images')
        print("Number of uploaded images:", len(uploaded_images)) 

        for uploaded_image in uploaded_images:
                ToolImage.objects.create(
                    tool=tool,
                    image=uploaded_image
                )

        return redirect('home')
    else:
        form = ToolForm()

    return render(request, 'tools/add_tool.html', {
        'form': form
    })