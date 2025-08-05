import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "tracker_project.settings")
django.setup()

from django.contrib.auth.models import User
from forms.models import customUser
from trail_pages.models import Trail

def populate_data():
    users_data = [
        {
            'first_name': 'Jason',
            'last_name': 'Mason',
            'email': 'jasonmason@gmail.com',
            'is_staff': True,
            'is_superuser': True
        },
        {
            'first_name': 'Jane',
            'last_name': 'Doe',
            'email': 'jane.doe07@hotmail.com',
            'is_staff': False,
            'is_superuser': False
        },
    ]

    for user_data in users_data:
        username = user_data['email']  # Using email as username
        if not User.objects.filter(username=username).exists():
            user = User.objects.create_user(
                username=username,  # required field
                first_name=user_data['first_name'],
                last_name=user_data['last_name'],
                email=user_data['email'],
                is_staff=user_data['is_staff'],
                is_superuser=user_data['is_superuser'],
            )
            user.set_password('Password123!')
            user.save()

            customUser.objects.create(user=user, account_status='Active')
            print(f"Created user: {username}")
        else:
            print(f"User {username} already exists, skipping.")

    # trail data
    trails_data = [
        {
            'name': 'Coast Track',
            'location': 'Royal National Park, NSW, Australia',
            'difficulty_level': 'Advanced',
            'trail_type': 'Point-to-Point',
            'distance': 26.0,
            'elevation_gain': 1200,
            'estimated_time': 8.0,
            'trail_conditions': '',
            'accessibility': '',
            'user_notes': 'The Coast Track is a 26 km one-way journey between Bundeena and Otford, tracing the dramatic sea cliffs, rainforests, and beaches of the Royal National Park. This iconic trail is best done as an overnight hike or a long day walk for fit and experienced bushwalkers. It features steep ascents and descents, creek crossings, and exposed sections, with highlights like Wedding Cake Rock, Eagle Rock, and the Figure Eight Pools. Camping is available at North Era for multi-day hikers, and water supplies should be carried in. The best time to walk is during the cooler months from April to October, when the trail is less hot and wildlife is more active.',
            'photo': 'coast-track-2.jpg'
        },
        {
            'name': 'Grand Canyon Loop',
            'location': 'Blackheath, NSW, Australia',
            'difficulty_level': 'Intermediate',
            'trail_type': 'Loop',
            'distance': 6.30,
            'elevation_gain': 260.0,
            'estimated_time': 4.00,
            'trail_conditions': '',
            'accessibility': '',
            'user_notes': 'The Grand Canyon Loop in the Blue Mountains National Park is a 6.3 km circuit that immerses hikers in a lush, prehistoric landscape of sandstone cliffs, cascading waterfalls, and fern-lined creeks. Beginning near Evans Lookout in Blackheath, the trail descends into a narrow canyon, offering a serene journey through ancient rainforest and unique rock formations. The path includes numerous steps and short steep sections, making it a moderately challenging hike that typically takes 3 to 4 hours to complete. Well-maintained and clearly signposted, the trail is suitable for hikers with a reasonable level of fitness. Highlights include tranquil waterfalls, moss-covered walls, and the chance to spot native wildlife in their natural habitat. For an optimal experience, it is recommended to hike the loop clockwise, allowing for a gradual ascent and the best vantage points of the canyons stunning features.',
            'photo': 'Evans_lookout_blue_mountains.jpg'
        },
        {
            'name': 'Barrenjoey Lighthouse Walk',
            'location': 'Palm Beach, NSW, Australia',
            'difficulty_level': 'Intermediate',
            'trail_type': 'Loop',
            'distance': 3.0,
            'elevation_gain': 113.0,
            'estimated_time': 45.0,
            'trail_conditions': '',
            'accessibility': '',
            'user_notes': 'The Barrenjoey Lighthouse Walk is a short but rewarding 2.5 km return trail that leads to the historic sandstone lighthouse overlooking Palm Beach and Broken Bay. Starting from Station Beach car park, the track offers two route options — the steep Smugglers Track or the more gradual Access Trail. The walk takes about 30 to 45 minutes return and is suitable for all fitness levels, with benches and viewing platforms along the way. At the top, visitors enjoy panoramic coastal views, historic buildings, and the chance to spot dolphins or migrating whales in season. Early mornings or late afternoons are ideal for photography and avoiding crowds.',
            'photo': 'barrenjoey-lighthouse-07.jpg'
        }, 
        {
            'name': 'Bouddi Coastal Walk',
            'location': 'Bouddi National Park, NSW, Australia',
            'difficulty_level': 'Intermediate',
            'trail_type': 'Point-to-Point',
            'distance': 9.0,
            'elevation_gain': 453.0,
            'estimated_time': 4.0,
            'trail_conditions': '',
            'accessibility': '',
            'user_notes': 'The Bouddi Coastal Walk is an 8.5 km one-way trail that hugs the stunning Central Coast coastline, offering breathtaking ocean views, sandstone cliffs, and secluded beaches. Starting at Putty Beach and ending at MacMasters Beach, this well-marked track includes boardwalks, forest paths, and beach stretches. The walk is rated moderate and typically takes 3 to 4 hours to complete, with options to turn back at several points for a shorter trip. Highlights include Gerrin Point Lookout, Maitland Bay, and the historic shipwreck of the S.S. Maitland. It is an ideal hike for those seeking a mix of bushland and coastal scenery, especially during whale migration season.',
            'photo': 'Bouddi-National-Park-1.jpg'
        },
        {
            'name': 'Burramoko Ridge (Hanging Rocks) Cycle Trail',
            'location': 'Blackheath, NSW, Australia',
            'difficulty_level': 'Intermediate',
            'trail_type': 'Loop',
            'distance': 10.0,
            'elevation_gain': 1013.0,
            'estimated_time': 2.0,
            'trail_conditions': '',
            'accessibility': '',
            'user_notes': 'The Burramoko Ridge Cycle Trail is a 10 km return ride along a fire trail leading to the stunning Hanging Rock lookout in the Blue Mountains. This scenic route offers peaceful bushland riding and ends with dramatic views over the Grose Valley.Starting from Ridgewell Road in Blackheath, the trail follows a relatively flat and wide gravel path through open forest, making it ideal for beginners and casual cyclists. The trail is rated easy to moderate and generally takes 1.5 to 2 hours return. Although the ride is not technically difficult, caution is needed near the cliff edges at the lookout. Highlights include views from Burramoko Head, seasonal wildflowers, and the remote, tranquil feel of the area. The ride is best undertaken during daylight hours in clear weather for maximum safety and visibility.',
            'photo': '220A7472.jpg'
        },
        {
            'name': 'Kentlyn Longhurst Trail',
            'location': 'Kentlyn, NSW, Australia',
            'difficulty_level': 'Beginner',
            'trail_type': 'Out & Back',
            'distance': 2.0,
            'elevation_gain': 300.0,
            'estimated_time': 30.0,
            'trail_conditions': '',
            'accessibility': '',
            'user_notes': 'Keith Longhurst Reserve offers a peaceful bushwalk through scenic Australian bushland. This natural escape features a variety of trails, including paths that follow the Georges River via Old Ford Road or lead to The Basin. Expect incredible views, a small waterfall, and a natural swimming hole. The trails are unsealed with some loose and rocky surfaces. A long, winding staircase near the bottom adds a little challenge. Still, it rewards you with river access and picturesque lookout points.At The Basin, you will enjoy breathtaking river views and bushland surroundings. Some parts of the trail pass near cliff edges, so caution is advised—especially as there are no fences in these areas. Along the way, you will see abundant native flora, including vibrant flowers and tall trees. Distant hills form a beautiful backdrop, and as you descend, the peaceful sound of flowing water adds to the relaxing vibe. The reserve is also home to many native animals, making it an excellent spot for nature lovers and photographers. Whether here for a short walk, a quiet spot to relax, or to explore new bushland trails, Keith Longhurst Reserve is a fantastic destination.',
            'photo': 'kentlyn.jpg'
        },
          {
            'name': 'Lockleys Pylon Walking Track',
            'location': 'Blackheath, NSW, Australia',
            'difficulty_level': 'Intermediate',
            'trail_type': 'Out & Back',
            'distance': 7.0,
            'elevation_gain': 182.0,
            'estimated_time': 3.0,
            'trail_conditions': '',
            'accessibility': '',
            'user_notes': 'The Lockleys Pylon walking track is a 7 km return hike that rewards walkers with breathtaking views over the Grose Valley, Mount Banks, and the iconic Blue Gum Forest. It is a relatively secluded trail offering panoramic vistas and a peaceful alpine heathland experience. Starting from the end of Mount Hay Road (unpaved and best suited for 4WDs or cars with high clearance), the track gently ascends through open woodland and windswept ridgelines before reaching the summit of Lockleys Pylon. The hike is graded as moderate, with some short climbs and uneven rocky surfaces, typically taking 2 to 3 hours to complete. The well-defined path makes it suitable for hikers with a basic to moderate fitness level. Highlights include sweeping views of Govetts Gorge, wildflowers in spring, and the striking contrast between heathland and dramatic sandstone cliffs. For the best experience, hike in the early morning or late afternoon for softer light and cooler temperatures. Be sure to bring water and sun protection, as the track is mostly exposed.',
            'photo': ''
        },
        {
            'name': 'Mt Kusciuszko Summit Walk',
            'location': 'Thredbo, NSW, Australia',
            'difficulty_level': 'Intermediate',
            'trail_type': 'Loop',
            'distance': 13.0,
            'elevation_gain': 2228.0,
            'estimated_time': 5.0,
            'trail_conditions': '',
            'accessibility': '',
            'user_notes': 'The Mount Kosciuszko Summit Walk is a 13 km return trail from Thredbo to the highest peak in Australia, offering sweeping alpine vistas and wildflower-dotted meadows in summer. Accessible via the Kosciuszko Express Chairlift, the trail begins at the top station and follows a gently undulating path to the summit. Suitable for walkers of moderate fitness, the hike takes around 4 to 5 hours round-trip and features well-maintained gravel paths and metal walkways. Along the way, hikers can admire Lake Cootapatamba, Australia’s highest lake, and spot native alpine wildlife. Due to snow cover, the walk is best tackled between late October and April.',
            'photo': '1800-mt-kusciuszko-charlotte-pass-sunset.jpg'
        },
        {
            'name': 'Northern Rivers Rail Trail',
            'location': 'Northern Rivers Region, NSW, Australia',
            'difficulty_level': 'Intermediate',
            'trail_type': 'Loop',
            'distance': 12.0,
            'elevation_gain': 156.0,
            'estimated_time': 2.50,
            'trail_conditions': '',
            'accessibility': '',
            'user_notes': 'The Northern Rivers Rail Trail is a scenic, family-friendly route that follows a disused railway corridor through the Northern Rivers hinterland. The completed Murwillumbah to Crabbes Creek section spans approximately 24 km and offers a safe, smooth path for walking and cycling. Beginning in Murwillumbah, the trail winds past sugarcane fields, farmland, and lush rainforest patches, with features like old tunnels and railway bridges adding a historical charm. The trail is rated easy to moderate and is suitable for all ages and fitness levels. It takes about 1.5 to 2.5 hours to cycle the full section one-way, with multiple rest areas and entry points along the route. Highlights include the Burringbar Range Tunnel, rural scenery, and a growing number of cafés and facilities supporting trail users. As additional sections are developed, the trail will connect more communities, making it one of the most exciting rail trail projects in the region.',
            'photo': 'northernriverstrail.jpg'
        },
        {
            'name': 'Plateau Circuit Loop Trail',
            'location': 'Border Ranges National Park, NSW, Australia',
            'difficulty_level': 'Intermediate',
            'trail_type': 'Loop',
            'distance': 7.0,
            'elevation_gain': 400.0,
            'estimated_time': 3.0,
            'trail_conditions': '',
            'accessibility': '',
            'user_notes': 'The Plateau Circuit Loop Trail is a 7 km circuit that winds through the lush rainforests and eucalypt woodlands of the Border Ranges National Park. This serene and scenic trail offers a peaceful journey through World Heritage-listed Gondwana forests and elevated viewpoints. Starting from the Brindle Creek Picnic Area, the trail loops around the plateau, providing a mix of shaded forest floor paths and open ridge sections. Interpretive signs and lookouts enhance the experience for both walkers and cyclists. The loop is rated moderate and typically takes 2 to 3 hours to complete on foot or slightly less when cycling. The trail is well-marked and includes short inclines and occasional uneven surfaces. Highlights include sweeping views of the Tweed Valley, ancient Antarctic beech trees, and abundant birdlife along the trail. The trail is especially enjoyable in spring and autumn when temperatures are mild and the forest is alive with seasonal blooms.',
            'photo': 'northernriverstrail.jpg'
        },
        {
            'name': 'Ruined Castle Walk',
            'location': 'Katoomba, NSW, Australia',
            'difficulty_level': 'Intermediate',
            'trail_type': 'Out & Back',
            'distance': 12.0,
            'elevation_gain': 1156.0,
            'estimated_time': 4.0,
            'trail_conditions': '',
            'accessibility': '',
            'user_notes': 'The Ruined Castle Walk is a 6.6 km return hike along the scenic Federal Pass, offering panoramic views of the Jamison Valley and dramatic rock formations shaped like a crumbling castle. Starting at the Golden Stairs near Katoomba, the trail winds through eucalyptus forest and passes remnants of historic mining activity before reaching the iconic Ruined Castle rock formation.This moderately challenging trail involves steep stair climbs and uneven terrain, taking around 3 to 4 hours to complete. Hikers are rewarded with 360-degree views from the summit, making it a popular day walk for both locals and tourists. It’s best to bring plenty of water and allow time for breaks, especially on warmer days.',
            'photo': 'ruined-castle-03.jpg'
        },
        {
            'name': 'Tommos Loop and Rocky Ponds Cycling Loop',
            'location': 'Stromlo Forest Park, NSW, Australia',
            'difficulty_level': 'Intermediate',
            'trail_type': 'Loop',
            'distance': 21.0,
            'elevation_gain': 156.0,
            'estimated_time': 2.5,
            'trail_conditions': '',
            'accessibility': '',
            'user_notes': 'The Tommos Loop and Rocky Ponds Cycling Loop is a 21 km trail offering a thrilling mountain biking experience through the scenic landscapes of Stromlo Forest Park. The trail features a mix of flowing descents, steady climbs, and natural bushland views that make it both challenging and rewarding. Starting near the main car park in Stromlo, the loop incorporates both singletrack and fire trails, weaving through regenerating forest and open terrain. Riders can enjoy switchbacks, berms, and some rocky technical sections along the way. The loop is rated moderate and generally takes 1.5 to 2.5 hours to complete depending on skill level and pace. It is a great trail for intermediate mountain bikers looking for variety in terrain. Highlights include panoramic ridgeline views, shaded woodland sections, and access to other connecting trails within the park. Early mornings and late afternoons are best for cooler temperatures and quieter trail conditions.',
            'photo': 'tommos-loop-and-rocky-ponds-cycling-route.jpg'
        },
    ]
    
    for trail_data in trails_data:
        if not Trail.objects.filter(name=trail_data['name']).exists():
            trail = Trail.objects.create(
                name=trail_data['name'],
                location=trail_data['location'],
                difficulty_level=trail_data['difficulty_level'],
                trail_type=trail_data['trail_type'],
                distance=trail_data['distance'],
                elevation_gain=trail_data['elevation_gain'],
                estimated_time=trail_data['estimated_time'],
                trail_conditions=trail_data.get('trail_conditions', ''),
                accessibility=trail_data.get('accessibility', ''),
                user_notes=trail_data['user_notes'],
                photo=trail_data['photo']
            )
            trail.save()
            print(f"Created trail: {trail_data['name']}")
        else:
            print(f"Trail '{trail_data['name']}' already exists, skipping.")

if __name__ == '__main__':
    populate_data()
