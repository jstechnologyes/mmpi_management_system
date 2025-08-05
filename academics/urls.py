from django.urls import path
from .views import (
    AcademicDashboardView,
    DepartmentListView, DepartmentCreateView, DepartmentUpdateView, DepartmentDeleteView,
    CourseListView, CourseCreateView, CourseUpdateView, CourseDeleteView,
    SemesterListView, SemesterCreateView, SemesterUpdateView, SemesterDeleteView,
    SubjectListView, SubjectCreateView, SubjectUpdateView, SubjectDeleteView,
    ClassRoutineListView, ClassRoutineCreateView, ClassRoutineUpdateView, ClassRoutineDeleteView,
)

urlpatterns = [
    path('dashboard/', AcademicDashboardView.as_view(), name='academic_dashboard'),

    # Department URLs
    path('department/', DepartmentListView.as_view(), name='department_list'),
    path('department/add/', DepartmentCreateView.as_view(), name='department_add'),
    path('department/edit/<int:pk>/', DepartmentUpdateView.as_view(), name='department_edit'),
    path('department/delete/<int:pk>/', DepartmentDeleteView.as_view(), name='department_delete'),

    # Course URLs
    path('course/', CourseListView.as_view(), name='course_list'),
    path('course/add/', CourseCreateView.as_view(), name='course_add'),
    path('course/edit/<int:pk>/', CourseUpdateView.as_view(), name='course_edit'),
    path('course/delete/<int:pk>/', CourseDeleteView.as_view(), name='course_delete'),

    # Semester URLs
    path('semester/', SemesterListView.as_view(), name='semester_list'),
    path('semester/add/', SemesterCreateView.as_view(), name='semester_add'),
    path('semester/edit/<int:pk>/', SemesterUpdateView.as_view(), name='semester_edit'),
    path('semester/delete/<int:pk>/', SemesterDeleteView.as_view(), name='semester_delete'),

    # Subject URLs
    path('subject/', SubjectListView.as_view(), name='subject_list'),
    path('subject/add/', SubjectCreateView.as_view(), name='subject_add'),
    path('subject/edit/<int:pk>/', SubjectUpdateView.as_view(), name='subject_edit'),
    path('subject/delete/<int:pk>/', SubjectDeleteView.as_view(), name='subject_delete'),

    # ClassRoutine URLs
    path('classroutine/', ClassRoutineListView.as_view(), name='classroutine_list'),
    path('classroutine/add/', ClassRoutineCreateView.as_view(), name='classroutine_add'),
    path('classroutine/edit/<int:pk>/', ClassRoutineUpdateView.as_view(), name='classroutine_edit'),
    path('classroutine/delete/<int:pk>/', ClassRoutineDeleteView.as_view(), name='classroutine_delete'),
]
