import json
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Count
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from .models import Employee
from .forms import EmployeeForm
from django.db import transaction

SORT_FIELDS = ['full_name', 'position', 'hire_date', 'salary']

def tree_view(request):
    roots = Employee.objects.filter(parent__isnull=True).only('id', 'full_name', 'position')
    root_ids = [r.id for r in roots]
    roots_with_children = set(
        Employee.objects.filter(parent_id__in=root_ids)
        .values_list('parent_id', flat=True)
    )
    return render(request, 'employees/tree.html', {
        'roots': roots,
        'roots_with_children': roots_with_children,
    })

def api_tree_children(request, employee_id):
    emp = get_object_or_404(Employee, pk=employee_id)
    children = (
        emp.subordinates.all()
        .annotate(children_count=Count('subordinates'))
        .only('id', 'full_name', 'position')
        .order_by('full_name')[:100]
    )
    data = [{
        'id': c.id,
        'full_name': c.full_name,
        'position': c.position,
        'children_count': c.children_count,
    } for c in children]
    return JsonResponse({'children': data, 'total': emp.subordinates.count()})

def employee_list(request):
    qs = Employee.objects.select_related('parent').all()
    q = request.GET.get('q', '').strip()
    sort = request.GET.get('sort', 'full_name')
    direction = request.GET.get('dir', 'asc')

    if q:
        qs = qs.filter(
            Q(full_name__icontains=q) |
            Q(position__icontains=q)
        )
    if sort in SORT_FIELDS:
        if direction == 'desc':
            sort = '-' + sort
        qs = qs.order_by(sort)
    return render(request, 'employees/list.html', {
        'employees': qs[:200],
        'q': q,
        'sort': sort,
        'dir': direction,
    })

def api_sort(request):
    qs = Employee.objects.all()
    q = request.GET.get('q', '').strip()
    sort = request.GET.get('sort', 'full_name')
    direction = request.GET.get('dir', 'asc')
    if q:
        qs = qs.filter(Q(full_name__icontains=q) | Q(position__icontains=q))
    if sort in SORT_FIELDS:
        if direction == 'desc':
            sort = '-' + sort
        qs = qs.order_by(sort)
    data = [{
        'id': e.id,
        'full_name': e.full_name,
        'position': e.position,
        'hire_date': e.hire_date.isoformat(),
        'salary': str(e.salary),
        'parent': e.parent.full_name if e.parent else '—',
        'photo': e.photo.url if e.photo else None,
    } for e in qs[:200]]
    return JsonResponse({'employees': data})

@login_required
def employee_create(request):
    form = EmployeeForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('employee_list')
    return render(request, 'employees/form.html', {'form': form, 'title': 'Создать сотрудника'})

@login_required
def employee_edit(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    old_parent_id = emp.parent_id
    form = EmployeeForm(request.POST or None, request.FILES or None, instance=emp)
    if request.method == 'POST' and form.is_valid():
        obj = form.save()
        if old_parent_id != obj.parent_id:
            # переподчиняем прямых подчинённых новому начальнику
            Employee.objects.filter(parent_id=obj.pk).update(parent_id=obj.parent_id)
        return redirect('employee_list')
    return render(request, 'employees/form.html', {'form': form, 'title': 'Редактировать сотрудника'})

@login_required
def employee_delete(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        emp.delete()
        return redirect('employee_list')
    return render(request, 'employees/confirm_delete.html', {'employee': emp})

@require_POST
def api_reparent(request):
    data = json.loads(request.body)
    employee_id = data.get('employee_id')
    new_parent_id = data.get('parent_id')
    Employee.objects.filter(pk=employee_id).update(parent_id=new_parent_id)
    return JsonResponse({'status': 'ok'})

@require_POST
def api_reparent(request):
    data = json.loads(request.body)
    employee_id = data.get('employee_id')
    new_parent_id = data.get('parent_id')
    with transaction.atomic():
        Employee.objects.filter(pk=employee_id).update(parent_id=new_parent_id)
    return JsonResponse({'status': 'ok'})