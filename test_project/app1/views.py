from django.shortcuts import render

from django.http import HttpResponse,JsonResponse

# Create your views here.

def jobs(request):

    jobs = [ 
    {"id": 1, "ttle": "Python Developer", "locaton": "Hyderabad", "experience": 2}, 
    {"id": 2, "ttle": "Java Developer", "locaton": "Bangalore", "experience": 3}, 
    {"id": 3, "ttle": "Frontend Developer", "locaton": "Hyderabad", "experience": 1}, 
    {"id": 4, "ttle": "Data Analyst", "locaton": "Chennai", "experience": 2} 
    ] 

    return JsonResponse({'status':'success','jobs':jobs})

def jobs_id(request,id):

    jobs = [ 
    {"id": 1, "ttle": "Python Developer", "locaton": "Hyderabad", "experience": 2}, 
    {"id": 2, "ttle": "Java Developer", "locaton": "Bangalore", "experience": 3}, 
    {"id": 3, "ttle": "Frontend Developer", "locaton": "Hyderabad", "experience": 1}, 
    {"id": 4, "ttle": "Data Analyst", "locaton": "Chennai", "experience": 2} 
    ]

    if request.method == 'GET':
        for job in jobs:
            if job["id"] == id:
                return JsonResponse({'job_id':job})
            else:
                return JsonResponse({  "error": "Job not found" })
            

def job_location(request,location):
    jobs = [ 
    {"id": 1, "title": "Python Developer", "location": "Hyderabad", "experience": 2}, 
    {"id": 2, "title": "Java Developer", "location": "Bangalore", "experience": 3}, 
    {"id": 3, "title": "Frontend Developer", "location": "Hyderabad", "experience": 1}, 
    {"id": 4, "title": "Data Analyst", "location": "Chennai", "experience": 2} 
    ]
 
    
    if request.method == 'GET':
        matched_jobs = []

        for job in jobs:
            if job["location"].lower() == location.lower():
                matched_jobs.append(job)

        if matched_jobs:
            return JsonResponse({"jobs": matched_jobs})
        else:
            return JsonResponse({"error": "Job location not found"}, status=404)



    



