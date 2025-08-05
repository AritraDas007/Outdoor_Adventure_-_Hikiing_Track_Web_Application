from django.shortcuts import render, redirect
from .models import Trail
from datetime import datetime
from django.http import HttpResponse

def home(request):
    return render(request, 'index.html')

def kentlyn(request):
    return render(request, "Trails/kentlyn-trail.html")

def grand_canyon(request):
    return render(request, 'Trails/grand-canyon-loop.html')

def locklyes(request):
    return render(request, 'Trails/lockleys_pylon.html')

def bouddi(request):
    return render(request, 'Trails/bouddi-walk.html')

def tommos(request):
    return render(request, 'Trails/tommos-loop.html')

def plateau(request):
    return render(request, 'Trails/plateau-circuit.html')

def northern_rivers(request):
    return render(request, 'Trails/northern-rivers.html')

def burramoko(request):
    return render(request, 'Trails/burramoko-ridge.html')

def trail_detail(request, id):
    trail = Trail.objects.get(id=id)  # Fetch the trail using the unique ID
    return render(request, 'Trails/trail_detail.html', {'trail': trail})

# New view to handle search and filter functionality
def trail_search(request):
    trails = Trail.objects.all()

    name = request.GET.get('trailName', '').strip()
    location = request.GET.get('location', '').strip()
    difficulty = request.GET.get('difficulty', '').strip()
    min_distance = request.GET.get('minDistance', '').strip()
    max_distance = request.GET.get('maxDistance', '').strip()
    trail_type = request.GET.get('trailType', '').strip()

    if name:
        trails = trails.filter(name__icontains=name)
    if location:
        trails = trails.filter(location__icontains=location)

    # Map form difficulty values to DB values
    difficulty_map = {
        'easy': 'Beginner',
        'medium': 'Intermediate',
        'hard': 'Advanced'
    }
    if difficulty in difficulty_map:
        trails = trails.filter(difficulty_level=difficulty_map[difficulty])
    elif difficulty:
        print(f"Warning: difficulty '{difficulty}' not in map.")

    # Convert distance inputs safely
    try:
        if min_distance:
            trails = trails.filter(distance__gte=float(min_distance))
        if max_distance:
            trails = trails.filter(distance__lte=float(max_distance))
    except ValueError:
        pass  # ignore invalid distance inputs

    # Map form trail_type values to DB values
    trail_type_map = {
        'loop': 'Loop',
        'out-and-back': 'Out & Back',
        'point-to-point': 'Point-to-Point'
    }
    if trail_type in trail_type_map:
        trails = trails.filter(trail_type=trail_type_map[trail_type])
    elif trail_type:
        print(f"Warning: trail_type '{trail_type}' not in map.")

    return render(request, 'Trails/trail_search_results.html', {'trails': trails})

def search_by_name(request):
    query = request.GET.get('search', '').strip()
    if query:
        trails = Trail.objects.filter(name__icontains=query)
    else:
        trails = Trail.objects.all()
    return render(request, 'Trails/trail_search_results.html', {'trails': trails})

def trail_search_filtering(request):
    return render(request, 'Trails/trail_search_filtering.html')


# New view to handle trail submission form
def trail_submission(request):
    if request.method == 'POST':
        name = request.POST.get('trailName')
        location = request.POST.get('location')
        difficulty = request.POST.get('difficulty')
        trail_type = request.POST.get('trailType')
        distance = request.POST.get('distance')
        elevation_gain = request.POST.get('elevation')
        estimated_time = request.POST.get('estimatedTime')
        gps_coordinates = request.POST.get('gps')
        start_end = request.POST.get('startEnd')
        trail_conditions = request.POST.get('conditions', '')
        accessibility = request.POST.get('accessibility', '')
        user_notes = request.POST.get('notes')
        photo = request.FILES.get('photos')

          # Convert 'estimated_time' to decimal format (hours as float)
        if estimated_time:
            try:
                # Handle the time in "HH:MM" format
                time_obj = datetime.strptime(estimated_time, "%H:%M")
                estimated_time = time_obj.hour + time_obj.minute / 60.0
            except ValueError:
                estimated_time = 0  # Default in case of an invalid time format
        else:
            estimated_time = 0


        # Create Trail instance
        trail = Trail.objects.create(
            name=name,
            location=location,
            difficulty_level=difficulty,
            trail_type=trail_type,
            distance=float(distance) if distance else 0,
            elevation_gain=float(elevation_gain) if elevation_gain else 0,
            estimated_time=estimated_time,
            gps_coordinates=gps_coordinates,
            start_point=start_end,
            end_point=start_end,
            trail_conditions=trail_conditions,
            accessibility=accessibility,
            user_notes=user_notes,
            photo=photo
        )
        trail.save()

        # Redirect to trail detail page of the new trail
        return redirect('trail_detail', id=trail.id)

    # GET request just renders the submission form
    return render(request, 'trail_submission_form.html')
