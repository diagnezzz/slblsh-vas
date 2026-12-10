"""Render informational pages without fetching post data."""

from django.shortcuts import render


def about(request):
    """Show information about Blogicum."""
    return render(request, 'pages/about.html')


def rules(request):
    """Show the rules for Blogicum users."""
    return render(request, 'pages/rules.html')
