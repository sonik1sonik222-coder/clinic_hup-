from rest_framework import viewsets
from .models import Doctor, ScheduleDoctor, ReviewDoctor, Specialization
from .serializers import (
    DoctorSerializer,
    ScheduleDoctorSerializer,
    ReviewDoctorSerializer,
    SpecializationSerializer,
)


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer


class ScheduleDoctorViewSet(viewsets.ModelViewSet):
    queryset = ScheduleDoctor.objects.all()
    serializer_class = ScheduleDoctorSerializer


class ReviewDoctorViewSet(viewsets.ModelViewSet):
    queryset = ReviewDoctor.objects.all()
    serializer_class = ReviewDoctorSerializer


class SpecializationViewSet(viewsets.ModelViewSet):
    queryset = Specialization.objects.all()
    serializer_class = SpecializationSerializer
