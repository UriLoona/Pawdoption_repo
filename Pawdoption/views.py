from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView
from django.views.generic. edit import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import AbstractUser
from .models import animal_posts, animal, shelter, acc_log
from django.urls import reverse_lazy
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

@login_required
def approve_post(request, pk):
    animalpost = animal_posts.objects.get(pk=pk)
    if request.user.is_manager:
        animalpost.is_approved = True
        animalpost.manager = request.user
        animalpost.save()
    return redirect('animalpost_detail', pk=pk)

@login_required
def activity_logs(request):
    if not request.user.is_manager:
        raise PermissionDenied

    logs = acc_log.objects.select_related('user', 'manager').order_by('-timestamp')
    return render(request, 'app/activity_logs.html', {'logs': logs})

class HomePageView(TemplateView):
    template_name = 'app/home.html'

class AboutPageView(TemplateView):
    template_name = 'app/about.html'

class A_PostListView(ListView):
    model = animal_posts
    context_object_name = 'animalposts'
    template_name = 'app/apost_list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        query = self.request.GET.get('q','').strip()
        if query:
            filtered_animalposts = animal_posts.objects.filter(title__icontains=query).order_by('created_at')
        else:
            filtered_animalposts = animal_posts.objects.all()
        context['animalposts'] = filtered_animalposts
        context['search_query'] = query
        return context

class A_PostDetailView(LoginRequiredMixin, DetailView):
    model = animal_posts
    context_object_name = 'animalpost'
    template_name = 'app/apost_detail.html'

    def dispatch(self, request, *args, **kwargs):
        post = self.get_object()

        if not post.is_approved:
            # allows managers only
            if not request.user.is_manager:
                raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)

class A_PostCreateView(LoginRequiredMixin, CreateView):
    model = animal_posts
    fields = ['title', 'animal', 'description', 'shelter']
    template_name = 'app/apost_create.html'
    success_url = reverse_lazy('animalpost')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['animals'] = animal.objects.all()
        context['shelters'] = shelter.objects.all()

        return context

class A_PostUpdateView(UpdateView):
    model = animal_posts
    fields = ['title', 'animal', 'description', 'shelter']
    template_name = 'app/apost_update.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['animals'] = animal.objects.all()
        context['shelters'] = shelter.objects.all()
        return context

class A_PostDeleteView(DeleteView):
    model = animal_posts
    template_name = 'app/apost_delete.html'
    success_url = reverse_lazy('animalpost')
