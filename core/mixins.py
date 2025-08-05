from django.contrib.auth.mixins import AccessMixin
from django.shortcuts import redirect
from django.contrib import messages

class AdminRequiredMixin(AccessMixin):
    """
    শুধুমাত্র অ্যাডমিন ইউজারদের জন্য অ্যাক্সেস নিশ্চিত করে।
    যদি ইউজার লগইন না থাকে বা অ্যাডমিন না হয়, তাহলে তাকে লগইন পেজে রিডাইরেক্ট করে।
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            # যদি লগইন না থাকে, তাহলে লগইন পেজে রিডাইরেক্ট করুন
            return self.handle_no_permission() # এটি AccessMixin এর ডিফল্ট বিহেভিওর (লগইন_ইউআরএল-এ রিডাইরেক্ট)
        if request.user.user_type != '1': # '1' অ্যাডমিন ইউজার টাইপের জন্য
            messages.error(request, "আপনার এই পেজ দেখার অনুমতি নেই।")
            return redirect('login') # অনুমতি না থাকলে লগইন পেজে বা অন্য কোনো পেজে রিডাইরেক্ট করুন
        return super().dispatch(request, *args, **kwargs)

class StudentRequiredMixin(AccessMixin):
    """
    শুধুমাত্র শিক্ষার্থী ইউজারদের জন্য অ্যাক্সেস নিশ্চিত করে।
    যদি ইউজার লগইন না থাকে বা শিক্ষার্থী না হয়, তাহলে তাকে লগইন পেজে রিডাইরেক্ট করে।
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if request.user.user_type != '3': # '3' শিক্ষার্থী ইউজার টাইপের জন্য
            messages.error(request, "আপনার এই পেজ দেখার অনুমতি নেই।")
            return redirect('login') # অনুমতি না থাকলে লগইন পেজে বা অন্য কোনো পেজে রিডাইরেক্ট করুন
        return super().dispatch(request, *args, **kwargs)

class TeacherRequiredMixin(AccessMixin):
    """
    শুধুমাত্র শিক্ষক ইউজারদের জন্য অ্যাক্সেস নিশ্চিত করে।
    যদি ইউজার লগইন না থাকে বা শিক্ষক না হয়, তাহলে তাকে লগইন পেজে রিডাইরেক্ট করে।
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if request.user.user_type != '2': # '2' শিক্ষক ইউজার টাইপের জন্য
            messages.error(request, "আপনার এই পেজ দেখার অনুমতি নেই।")
            return redirect('login') # অনুমতি না থাকলে লগইন পেজে বা অন্য কোনো পেজে রিডাইরেক্ট করুন
        return super().dispatch(request, *args, **kwargs)