from django.http import HttpResponse

def navigator(request):
    return HttpResponse('''<a 
                        href="https://www.youtube.com/watch?v=RAwntanK4wQ&list=PLwgFb6VsUj_lQTpQKDtLXKXElQychT_2j">
                        1. complete python course </a>'''
                        
                        '''<a 
                        href="https://www.youtube.com/watch?v=DD3ou9sa3Z8&list=PLu0W_9lII9agAiWp6Y41ueUKx1VcTRxmf">
                        2. Complete flask course </a>'''
                        )

    

