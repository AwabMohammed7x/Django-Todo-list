from multiprocessing import context
from pyexpat import model
import re

from django import template
from django.shortcuts import redirect, render 
from . models import Tasks 
from .forms import TaskForm ,Reportform
from django.views.generic import TemplateView,FormView,ListView,CreateView,DetailView,UpdateView,DeleteView
from django.urls import reverse_lazy
# Create your views here.

def home(request):

    return render(request,'tasks/home.html',{})

class Add_task(CreateView):
    model=Tasks
    template_name='tasks/add_task.html'
    form_class=TaskForm
    success_url = reverse_lazy('home')
    def form_valid(self,form):
        form.instance.user=self.request.user
        return super().form_valid(form)
    
class Task_list(ListView):
    model=Tasks
    template_name='tasks/task_list.html'
    context_object_name='tasks'

    def get_queryset(self):
        return Tasks.objects.filter(user_id=self.request.user.id).order_by('-created_at')
    
    def get_context_data(self, **kwargs):

        context= super().get_context_data(**kwargs)

        context['count_tasks']=Tasks.objects.filter(user_id=self.request.user.id).count()

        context['count_the_done_task']=Tasks.objects.filter(user_id=self.request.user.id,status='completed').count()

        context['his_name']=self.request.user.username
        return context

class Update_task(UpdateView):
    model=Tasks
    template_name='tasks/update_task.html'
    form_class=TaskForm
    success_url = reverse_lazy('task_list')
    def get_queryset(self):
        return Tasks.objects.filter(user_id=self.request.user.id)
    
class Delete_task(DeleteView):
    model=Tasks
    template_name='tasks/delete_task.html'
    success_url = reverse_lazy('task_list')
    def get_queryset(self):
        return Tasks.objects.filter(user_id=self.request.user.id)

class About(TemplateView):
    template_name = 'tasks/about.html'

    
class Formview(FormView):
    template_name ='tasks/report.html'

    form_class=Reportform

    success_url= reverse_lazy('home')

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)
    
class Details(DetailView):
    model=Tasks
    template_name='tasks/details.html'
    context_object_name='task'

    def get_queryset(self):
        return Tasks.objects.filter(user_id=self.request.user.id)