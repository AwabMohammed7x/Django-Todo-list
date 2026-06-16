from django.db import models
# Create your models here.
class User(models.Model):
    name = models.CharField(max_length=100,verbose_name=('الاسم'))
    email = models.EmailField(unique=True,verbose_name=('البريد الالكتروني'))

    def __str__(self):
        return self.name
    
class Tasks(models.Model):
    STATUS_CHOICES=[
        ('pending', 'تحت التنفيذ'),
        ('completed', 'مكتملة'),
    ]
    title=models.CharField(max_length=100,verbose_name=('اسم المهمه'))
    descriptions=models.TextField(max_length=100,verbose_name=('المحتوى'))
    created_at=models.DateTimeField(auto_now_add=True,verbose_name=('الزمن'))
    user_id=models.ForeignKey(User,on_delete=models.CASCADE,null=1,)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return self.title
    
class Report(models.Model):
    name = models.CharField(max_length=100,verbose_name=('اسم البلاغ '))
    descriptions=models.TextField(max_length=100,verbose_name=('البلاغ'))
    created_at=models.DateTimeField(auto_now_add=True,verbose_name=('الزمن'))
    def __str__(self):
        return self.name
    

class UserStreak(models.Model):
    # ربط الـ Streak بمستخدم واحد فقط (علاقة رأس برأس)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='streak')
    
    # عداد الأيام المتتالية الحالية
    current_streak = models.IntegerField(default=0)
    
    # أعلى رقم Streak وصل ليه المستخدم (للإنجازات)
    highest_streak = models.IntegerField(default=0)
    
    # تاريخ آخر يوم أكمل فيه جميع المهام
    last_completed_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - Streak: {self.current_streak}"
    