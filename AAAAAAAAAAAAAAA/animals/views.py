from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.shortcuts import render
from unicodedata import category

from .forms import AnimalForm
from .models import Animal


def animal_list_view(request):
    category = request.GET.get("category") or ""
    query = request.GET.get("q") or ""
    status = request.GET.get("status") or ""

    animals = Animal.objects.all()
    # animals = Animal.objects.filter(category = 'cat')
    if category:
        animals = animals.filter(category=category)

    if status:
        animals = animals.filter(status=status)

    if query:
        animals = animals.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )

    total_count = Animal.objects.count()
    in_shelter_count = Animal.objects.filter(status='in_shelter').count()
    adopted_count = Animal.objects.filter(status='adopted').count()
    cat_count = Animal.objects.filter(category = 'cat').count()

    context = {
        "animals": animals,
        "current_category": category,
        "current_status": status,
        "search_query": query,
        "total_count": total_count,
        "in_shelter_count": in_shelter_count,
        "adopted_count": adopted_count,
        "cat_count": cat_count,
    }
    return render(request, "animals/animal_list.html", context)


def animal_detail_view(request, pk: int):
    animal = get_object_or_404(Animal, pk=pk)
    return render(request, "animals/animal_detail.html", {"animal": animal})


def statistics_view(request):
    animals = Animal.objects.all()

    stats = {
        'total': animals.count(),
        'cats': animals.filter(category='cat').count(),
        'dogs': animals.filter(category='dog').count(),
        'birds': animals.filter(category='bird').count(),
        'in_shelter': animals.filter(status='in_shelter').count(),
        'adopted': animals.filter(status='adopted').count(),
    }

    if stats['total'] > 0:
        stats['adoption_rate'] = round((stats['adopted'] / stats['total']) * 100, 1)
    else:
        stats['adoption_rate'] = 0

    context = {
        'stats': stats,
        'animals': animals,
    }
    return render(request, 'animals/statistics.html', context)


# def add_animal_view(request):
#     if request.method == 'POST':
#         form = AnimalForm(request.POST, request.FILES)
#         if form.is_valid():
#             form.save()
#             return redirect('animals:list')
#     else:
#         form = AnimalForm()
#
#     return render(request, 'animals/add_animal.html', {'form': form})