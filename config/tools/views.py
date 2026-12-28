from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from .forms import ToolForm
from django.shortcuts import render, get_object_or_404
from .models import Tool, ToolImage


def home(request):
    tools = Tool.objects.filter(
        status='active',
        is_available=True
    ).select_related('owner', 'category')

    context = {
        'tools': tools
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

            uploaded_image = request.FILES.get('image')

            if uploaded_image:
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
