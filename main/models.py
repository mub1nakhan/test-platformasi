from django.db import models

# Create your models here.



class  Question(models.Model):
    body = models.TextField(null=True,blank=True)
    point = models.PositiveIntegerField(default=5)
    negative_point = models.PositiveIntegerField(default=0)
    def __str__(self):
        return self.body[:20]

class Option(models.Model):
    question = models.ForeignKey("main.Question", on_delete=models.CASCADE)
    body = models.CharField(max_length=257)
    is_correct = models.BooleanField(default=False)



class Test(models.Model):
    title = models.CharField(max_length=255)
    description = models.CharField(max_length=222)
    author = models.CharField(max_length=32)
    
    level_choices = (
        ("beginner", "boshlang'ich"),
        ("elementary","o'rtacha"),
        ("intermediate","yuqori"),
        ("advanced","oliy")
    )
    level = models.CharField(max_length=15,choices=level_choices,default="elementary")
    
    questions = models.ManyToManyField(Question)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    
    def __str__(self):
        return self.title
    
    def get_questions_count(self):
        return self.questions.count()
    

class Result(models.Model):
    name = models.CharField(max_length=255)
    point = models.IntegerField(default=0)
    time = models.IntegerField(default=0)
    test = models.ForeignKey(Test,on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.name} - {self.point}"
    
    