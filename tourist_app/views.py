from django.shortcuts import render, redirect, get_object_or_404
from rest_framework import viewsets
from .models import Destination
from .serializers import DestinationSerializer
from .forms import DestinationForm


class DestinationViewSet(viewsets.ModelViewSet):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer


def destination_list(request):
    destinations = Destination.objects.all()
    return render(request, 'destination_list.html', {'destinations': destinations})


def destination_create(request):
    form = DestinationForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('destination_list')
    return render(request, 'destination_form.html', {'form': form})


def destination_update(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    form = DestinationForm(request.POST or None, request.FILES or None, instance=destination)
    if form.is_valid():
        form.save()
        return redirect('destination_list')
    return render(request, 'destination_form.html', {'form': form})


def destination_delete(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    if request.method == 'POST':
        destination.delete()
        return redirect('destination_list')
    return render(request, 'destination_delete.html', {'destination': destination})
