from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def reports_view(request):
    """View displaying embedded Power BI analytics dashboards and filters."""
    return render(request, 'reports/reports.html')
