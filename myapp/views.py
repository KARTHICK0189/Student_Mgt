from django.shortcuts import render,redirect

# Create your views here.
from .models import Student
from .forms import StudentForm


def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'std_form.html', {'stdform': form})



def student_list(request):
    students = Student.objects.all()
    return render(request, 'std_list.html', {'std_data': students})



def update_student(request, id):
    select_student = Student.objects.get(id=id)
    if request.method == 'POST':
        up_std= StudentForm(request.POST, instance=select_student)
        if up_std.is_valid():
            up_std.save()
            return redirect('student_list')
    else:
        up_std = StudentForm(instance=select_student)
    return render(request, 'std_form.html', {'stdform':up_std})



def delete_student(request,id):
    selected_student = Student.objects.get(id=id)
    if request.method == 'POST':
        selected_student.delete()
        return redirect('student_list')
    return render(request, 'std_delete.html', {'del_std': selected_student})