from multiprocessing import context
from pyexpat import model
import re

from django import template
from django.shortcuts import redirect, render, get_object_or_404 
from .models import Tasks, UserStreak 
from .forms import TaskForm, Reportform
from django.views.generic import TemplateView, FormView, ListView, CreateView, DetailView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.utils import timezone
from datetime import timedelta
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
# Create your views here.

def home(request):
    return render(request, 'tasks/home.html', {})

class Add_task(CreateView):
    model = Tasks
    template_name = 'tasks/add_task.html'
    form_class = TaskForm
    success_url = reverse_lazy('home')
    
    def form_valid(self, form):
        # ⬅️ التعديل السحري هنا: بنحفظ بالـ ID الرقمي مباشرة عشان نتخطى كائن ديجانجو الكسول
        form.instance.user_id_id = self.request.user.id
        return super().form_valid(form)
    
class Task_list(LoginRequiredMixin,ListView):
    model = Tasks
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'

    def get_queryset(self):
        if self.request.user.is_authenticated:
            # تشغيل دالة تصفير اليوم الجديد بأمان
            reset_tasks_for_new_day(self.request.user)
            # التعديل: الفلترة عبر الحقل الحقيقي في الداتا بيز user_id_id باستخدام الرقم
            return Tasks.objects.filter(user_id_id=self.request.user.id).order_by('-created_at')
        return Tasks.objects.none()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            context['count_tasks'] = Tasks.objects.filter(user_id_id=self.request.user.id).count()
            context['count_the_done_task'] = Tasks.objects.filter(user_id_id=self.request.user.id, status='completed').count()
            context['his_name'] = self.request.user.username
            
            # جلب الستريك بأمان باستخدام الرقم
            streak_obj, _ = UserStreak.objects.get_or_create(user_id=self.request.user.id)
            context['current_streak'] = streak_obj.current_streak
        else:
            context['count_tasks'] = 0
            context['count_the_done_task'] = 0
            context['his_name'] = "ضيف"
        return context

class Update_task(UpdateView):
    model = Tasks
    template_name = 'tasks/update_task.html'
    form_class = TaskForm
    success_url = reverse_lazy('task_list')
    
    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Tasks.objects.filter(user_id_id=self.request.user.id)
        return Tasks.objects.none()
        
    def form_valid(self, form):
        response = super().form_valid(form)
        if self.request.user.is_authenticated:
            update_user_streak(self.request.user)
        return response
    
class Delete_task(DeleteView):
    model = Tasks
    template_name = 'tasks/delete_task.html'
    success_url = reverse_lazy('task_list')
    
    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Tasks.objects.filter(user_id_id=self.request.user.id)
        return Tasks.objects.none()

class About(TemplateView):
    template_name = 'tasks/about.html'

class Formview(FormView):
    template_name = 'tasks/report.html'
    form_class = Reportform
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)
    
class Details(DetailView):
    model = Tasks
    template_name = 'tasks/details.html'
    context_object_name = 'task'

    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Tasks.objects.filter(user_id_id=self.request.user.id)
        return Tasks.objects.none()


# ==================== الدالات المساعدة (Helper Functions) ====================

def update_user_streak(user):
    today = timezone.now().date()
    yesterday = today - timedelta(days=1)
    
    # استخدام user_id=user.id لضمان الوصول المباشر بالرقم
    streak_obj, created = UserStreak.objects.get_or_create(user_id=user.id)
    
    total_tasks = Tasks.objects.filter(user_id_id=user.id).count()
    completed_tasks = Tasks.objects.filter(user_id_id=user.id, status='completed').count()
    
    if total_tasks == 0 or completed_tasks < total_tasks:
        return
        
    last_date = streak_obj.last_completed_date
    
    if last_date == yesterday:
        streak_obj.current_streak += 1
    elif last_date == today:
        pass 
    else:
        streak_obj.current_streak = 1 
        
    if streak_obj.current_streak > streak_obj.highest_streak:
        streak_obj.highest_streak = streak_obj.current_streak
        
    streak_obj.last_completed_date = today
    streak_obj.save()


def reset_tasks_for_new_day(user):
    today = timezone.now().date()
    streak_obj, created = UserStreak.objects.get_or_create(user_id=user.id)
    
    if streak_obj.last_completed_date and streak_obj.last_completed_date < today:
        # تصفير المهام الروتينية لليوم الجديد بأمان عبر الـ ID الصريح
        Tasks.objects.filter(user_id_id=user.id).update(status='pending')


def complete_task_action(request, pk):
    if not request.user.is_authenticated:
        return redirect('home')
        
    # جلب المهمة بأمان عبر الـ ID الرقمي لليوزر
    task = get_object_or_404(Tasks, pk=pk, user_id_id=request.user.id)
    
    task.status = 'completed'
    task.save()
    
    update_user_streak(request.user)
    return redirect('task_list')