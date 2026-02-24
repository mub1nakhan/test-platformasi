from django.shortcuts import render
from .models import Test,Question,Option
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Test, Result, Option
# Create your views here.


@csrf_exempt
def submit_test(request, test_id):

    if request.method == "POST":

        data = json.loads(request.body)

        name = data.get("name", "Anonymous")

        time_spent = data.get("time")

        answers = data.get("answers")


        test = Test.objects.get(id=test_id)

        result = Result.objects.create(
            name=name,
            time=time_spent,
            test=test
        )


        total_point = 0


        for question_id, option_id in answers.items():

            option = Option.objects.get(id=option_id)

            is_correct = option.is_correct

            question = option.question


            if is_correct:
                total_point += question.point
            else:
                total_point -= question.negative_point




        result.point = total_point
        result.save()


        return JsonResponse({
            "status":"success",
            "point": total_point
        })

def index(request):
    tests = Test.objects.all()
    context = {
        "tests": tests
    }
    return render(request,"index.html",context)

def test_detail(request, pk):
    test = Test.objects.get(id=pk)
    questions_count = test.get_questions_count()
    context = {
        "test":test,
        "questions_count": questions_count
    }
    return render(request,"test_detail.html",context)

def test_solve(request, test_id):

    test = Test.objects.prefetch_related(
        "questions__option_set"
    ).get(id=test_id)

    return render(request,"test_solve.html",{
        "test":test
    })

