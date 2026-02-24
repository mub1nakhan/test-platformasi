from django.contrib import admin
from .models import Test, Question, Option, Result
# Register your models here.


class OptionInline(admin.TabularInline):
    model = Option
    extra = 2
    min_num = 2
    
@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ["id", "body", "point", "negative_point"]
    list_display_links = ["body"]
    inlines =[OptionInline]
    
@admin.register(Test)
class TestAdmin(admin.ModelAdmin):
    list_display = ["id","title","author","get_questions_count"]
    filter_horizontal = ["questions"]
    
    
    def get_questions_count(self,obj):
        return obj.questions.count()
    
admin.site.register(Result)