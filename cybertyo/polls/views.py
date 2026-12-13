from django.db.models import F
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.views import generic
from django.utils import timezone
from django.db import connection
#flaw 1 fix: from django.contrib.auth.decorators import login_required
#falw 1 fix: from django.contrib.auth.mixins import LoginRequiredMixin

from .models import Choice, Question


class IndexView(generic.ListView): #fix for problem 1: (LoginRequiredMixin, generic.ListView):
    template_name = "polls/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        return Question.objects.filter(pub_date__lte=timezone.now()).order_by("-pub_date")[:5]


class DetailView(generic.DetailView): #fix for problem 1: (LoginRequiredMixin, generic.DetailView):
    model = Question
    template_name = "polls/detail.html"

    def get_queryset(self):
        """
        Excludes any questions that aren't published yet.
        """
        return Question.objects.filter(pub_date__lte=timezone.now())



class ResultsView(generic.DetailView): #fix for problem 1: (LoginRequiredMixin, generic.DetailView):
    model = Question
    template_name = "polls/results.html"


# flaw 1 fix: @login_required
def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        # Redisplay the question voting form.
        return render(
            request,
            "polls/detail.html",
            {
                "question": question,
                "error_message": "You didn't select a choice.",
            },
        )
    else:
        selected_choice.votes = F("votes") + 1
        selected_choice.save()
        # Always return an HttpResponseRedirect after successfully dealing
        # with POST data. This prevents data from being posted twice if a
        # user hits the Back button.
        return HttpResponseRedirect(reverse("polls:results", args=(question.id,)))

def search(request):
        query = request.GET.get("q")
        columns = []
        rows = []
        if query:
            with connection.cursor() as cursor:
                    sql = f"SELECT * FROM polls_question WHERE question_text LIKE '%{query}%'" #flaw 4 fix: sql = "SELECT * FROM polls_question WHERE question_text LIKE %s"
                    cursor.execute(sql) #flaw 4 fix: cursor.execute(sql, [f"%{query}%"])
                    columns = [col[0] for col in cursor.description]
                    rows = cursor.fetchall()
        return render(request, "polls/search.html", {"columns": columns, "rows": rows, "query": query})
            

