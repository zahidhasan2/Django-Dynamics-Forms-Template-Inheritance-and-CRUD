from django.shortcuts import render,HttpResponse,redirect
from . import models
from . import forms
from django.contrib import messages
from django.views.generic import ListView,UpdateView,DeleteView,CreateView
from django.urls import reverse_lazy

# Create your views here.

# def home(request):
#     print(request.POST)
#     if request.method=='POST':
#         name=request.POST.get('name')
#         email=request.POST.get('email')
#         phone=request.POST.get('phone')
#         password=request.POST.get('password')
#         checkbox=request.POST.get('checkbox')
#         photo=request.FILES.get('photo')
        
#         if checkbox=='on':
#             checkbox=True
#         else:
#             checkbox=False    
        
#         student=models.Student(name=name,email=email,phone=phone,password=password,checkbox=checkbox,photo=photo)
#         student.save()
#         return HttpResponse("student created successfully")
    
#     return render(request,'student/index.html')

def create_student(request):
    if request.method=='POST':
        form=forms.StudentForm(request.POST,request.FILES)
        if  form.is_valid():
            form.save()
            messages.add_message(request, messages.SUCCESS, 'Student created  successfully.')

            return redirect('home')
    else:
        form=forms.StudentForm()
    return render(request,'student/create_edit_student.html', {'form':form})


# class based

class CreateStudent(CreateView):
    form_class=forms.StudentForm
    success_url=reverse_lazy('home')
    template_name='student/create_edit_student.html'
    def form_valid(self, form):
        """If the form is valid, save the associated model."""
        messages.add_message(self.request, messages.SUCCESS, 'Student created  successfully.')
        return super().form_valid(form)
    
    

#for function based views
def home(request):
    students=models.Student.objects.all()
    return render(request,'student/index.html',{'students':students})

# for class based views
class StudentList(ListView):
    model = models.Student	
    template_name='student/index.html'
    context_object_name='students'

def update_student(request,id):
    form=forms.StudentForm()
    student=models.Student.objects.get(id=id)
    form=forms.StudentForm(instance=student)
    if request.method=='POST':
        form=forms.StudentForm(request.POST,request.FILES,instance=student)
        if  form.is_valid():
            form.save()
            messages.add_message(request, messages.SUCCESS, 'Student updated  successfully.')
            return redirect('home')
    return render(request,'student/create_edit_student.html', {'form':form,'edit':True})


# class
class updateStudentData(UpdateView):
    form_class=forms.StudentForm
    model=models.Student
    template_name='student/create_edit_student.html'
    success_url=reverse_lazy('home')
    pk_url_kwarg='id'
    def form_valid(self, form):
        """If the form is valid, save the associated model."""
        messages.add_message(self.request, messages.SUCCESS, 'Student updated  successfully.')
        return super().form_valid(form)
    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['edit']=True
        return context
    
    
def delete_student(request,id):
    student=models.Student.objects.get(id=id)
    student.delete()
    messages.add_message(request, messages.SUCCESS, 'Student deleted  successfully.')
    return redirect('home')

# class based
class DeleteStudent(DeleteView):
    model=models.Student
    pk_url_kwarg='id'
    success_url=reverse_lazy('home')
    template_name='student/delete_student.html'
    
    def delete(self, request, *args, **kwargs):
        messages.add_message(request, messages.SUCCESS, 'Student deleted  successfully.')
        return super().delete(request, *args, **kwargs)
    