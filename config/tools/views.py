from django.shortcuts import render
from .models import Tool


def home(request):
    tools = Tool.objects.filter(
        status='active',
        is_available=True
    ).select_related('owner', 'category')

    context = {
        'tools': tools
    }

    return render(request, 'tools/home.html', context)