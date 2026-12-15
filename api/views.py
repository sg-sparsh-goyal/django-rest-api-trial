from rest_framework import generics, status
from rest_framework.permissions import AllowAny
from .models import BlogPost
from .serializers import BlogPostSerializer
from rest_framework.response import Response
from rest_framework.views import APIView


class BlogPostListCreate(generics.ListCreateAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer

    def delete(self, request, *args, **kwargs):
        BlogPost.objects.all().delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class BlogPostRetrieveUpdateDestory(generics.RetrieveUpdateDestroyAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer
    lookup_field = "pk"

class BlogPostCustom(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        title = request.query_params.get('title')

        if title:
            blogs = BlogPost.objects.filter(title__icontains=title)
        else:
            blogs = BlogPost.objects.all()

        serializer = BlogPostSerializer(blogs, many=True)
        return Response(serializer.data)