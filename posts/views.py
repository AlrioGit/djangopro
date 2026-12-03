from django.shortcuts import get_object_or_404, redirect, render

from .models import Post


def post_list(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        text = request.POST.get('text', '').strip()
        if title and text:
            Post.objects.create(title=title, text=text)
        return redirect('post_list')

    posts = Post.objects.order_by('-created_at')
    return render(request, 'posts/post_list.html', {'posts': posts})


def edit_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        text = request.POST.get('text', '').strip()
        if title and text:
            post.title = title
            post.text = text
            post.save()
            return redirect('post_list')

    return render(request, 'posts/post_list.html', {
        'posts': Post.objects.order_by('-created_at'),
        'editing_post': post,
    })


def delete_post(request, post_id):
    if request.method == 'POST':
        post = get_object_or_404(Post, id=post_id)
        post.delete()
    return redirect('post_list')
