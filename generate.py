#!/usr/bin/env python3
"""Generate validation landing pages for Shopify vertical app ideas.
Speed game: many shots, one hits. Each page = one niche pain + waitlist form.
"""
import os, html

OUT = os.path.join(os.path.dirname(__file__), "site")
os.makedirs(OUT, exist_ok=True)

# (slug, app name, audience, pain headline, sub, price)
NICHES = [
 ("bakery","BatchDay","bakeries","Sold more croissants than you can bake?","Daily production caps and a bake sheet that prints itself. Orders stop when the day is full.",19),
 ("b2b-returns","CreditFlow","wholesale stores","Wholesale returns shouldn't live in your inbox.","RMA approval, inspection, and tax-ready credit notes in one flow.",49),
 ("csa","BoxShare","farms and CSA programs","Your CSA members deserve better than a spreadsheet.","Box contents, swaps, pickup windows and SMS reminders in one place.",19),
 ("butcher","CutDay","butcher shops","Meat shares without the phone tag.","Share subscriptions, cut sheets and pickup scheduling for butchers.",29),
 ("wine","VineCheck","wine shops","Age checks and shipping rules, handled.","State-by-state wine compliance records without the legal headache.",49),
 ("rental","RentBoard","rental shops","Double-booked again?","Rental calendars with deposits and overbooking protection built in.",29),
 ("auto-parts","FitCheck","auto parts stores","Wrong part, returned part.","Year-make-model fitment that stops wrong orders before checkout.",29),
 ("florist","PetalDate","florists","Another order with no delivery date?","Checkout-enforced delivery dates, daily caps, card printing and route sheets.",29),
 ("coffee-roaster","RoastDay","coffee roasters","Roasting to order shouldn't mean chaos.","Roast-day batching, subscription skips and freshness windows.",19),
 ("meal-prep","PrepBoard","meal prep companies","Sunday prep, sorted by Friday.","Weekly menus, order cutoffs and production lists for meal prep.",29),
 ("pet-grooming","GroomBook","pet groomers","Grooming slots that fill themselves.","Service booking with deposits, reminders and no-show protection.",19),
 ("barber","ChairTime","barbershops","Empty chairs cost more than rent.","Chair booking, deposits and walk-in queue in one board.",19),
 ("salon","SalonSlots","salons","No-shows eating your Saturdays?","Deposits, reminders and waitlists that backfill cancellations.",19),
 ("tattoo","InkBook","tattoo studios","Consultations, deposits, flash days.","Booking built for tattoo artists, not generic calendars.",19),
 ("photography","ShootDay","photographers","Mini sessions without the DM chaos.","Session booking, contracts and galleries in one flow.",19),
 ("wedding","VowBoard","wedding vendors","Wedding dates, held properly.","Date holds, deposits and vendor timelines.",29),
 ("catering","CaterCap","caterers","Catering orders capped by your kitchen.","Per-day capacity, prep sheets and delivery windows.",29),
 ("food-truck","TruckStops","food trucks","Where's the truck today?","Location calendar, pre-orders and pickup windows.",19),
 ("brewery","TapBoard","breweries","Taproom releases without the line.","Release reservations, limits per customer and pickup codes.",29),
 ("distillery","StillDay","distilleries","Bottle releases, fairly allocated.","Lottery and reservation tools for limited bottles.",29),
 ("cheese","CurdBoard","cheese shops","Cut-to-order, weighed right.","Weight-based pricing and pickup scheduling for cheese counters.",19),
 ("seafood","CatchDay","seafood markets","Today's catch, sold today.","Daily catch lists, weight pricing and pickup windows.",19),
 ("produce","HarvestBox","produce stands","Harvest boxes that sell out cleanly.","Weekly boxes, swaps and farm pickup scheduling.",19),
 ("plants","LeafDay","plant shops","Plant drops without oversell.","Limited drops, local pickup and care cards.",19),
 ("nursery","GardenSlots","garden centers","Spring rush, under control.","Pickup slots, bulk orders and delivery zones.",19),
 ("hardware","ToolRent","hardware stores","Tool rental without the clipboard.","Rental deposits, due dates and late fees handled.",29),
 ("bike-shop","BikeBench","bike shops","Repair queue, visible to customers.","Service intake, status texts and pickup alerts.",19),
 ("ski-rental","SlopeRent","ski rentals","Ski rental lines, gone.","Size-based reservations and waiver forms.",29),
 ("boat-rental","DockTime","boat rentals","Boats booked, waivers signed.","Hourly rentals with deposits and weather holds.",49),
 ("equipment-rental","YardRent","equipment rentals","Heavy equipment, booked right.","Day-rate rentals, delivery zones and damage deposits.",49),
 ("party-rental","PartyKit","party rentals","Tables, chairs, tents — counted.","Inventory-aware party rental booking.",29),
 ("costume","CostumeCloset","costume shops","Halloween rush, managed.","Costume reservations with cleaning turnaround built in.",19),
 ("formalwear","FitDay","formalwear shops","Prom season without panic.","Fitting appointments and rental tracking.",19),
 ("jewelry","BenchBook","jewelers","Repairs tracked, customers calm.","Repair intake, estimates and pickup alerts.",29),
 ("watch-repair","TickBoard","watch repair shops","Every watch, accounted for.","Repair tracking with photo intake.",29),
 ("shoe-repair","SoleBoard","shoe repair shops","Tickets lost, shoes found.","Repair tickets with SMS status updates.",19),
 ("tailor","StitchBook","tailors","Alterations due when promised.","Fitting slots and due-date board.",19),
 ("dry-cleaner","PressDay","dry cleaners","Pickup routes that run themselves.","Route scheduling and ready alerts.",19),
 ("laundromat","WashSlots","laundromats","Wash-and-fold, by the slot.","Drop-off scheduling and ready texts.",19),
 ("car-detailing","DetailDay","detailers","Detailing slots that stick.","Packages, deposits and weather rescheduling.",19),
 ("car-wash","WashClub","car washes","Memberships without the plastic card.","Wash memberships and plate recognition lists.",29),
 ("tire-shop","TireSlots","tire shops","Seasonal changeover, booked solid.","Tire storage tracking and swap appointments.",29),
 ("mechanic","BayBoard","auto repair shops","Bays full, phones quiet.","Appointment booking with status texts.",29),
 ("vet","VetSlots","vet clinics","Appointments pet parents keep.","Booking, reminders and vaccine due lists.",29),
 ("pet-boarding","StayBoard","pet boarding","Kennels full, not overfull.","Boarding capacity, vaccine records and updates.",29),
 ("dog-training","PupClass","dog trainers","Classes that fill and stay filled.","Class enrollment, waitlists and homework.",19),
 ("horse-boarding","StableBoard","stables","Stalls, lessons, farrier days.","Boarding and lesson scheduling for stables.",29),
 ("music-lessons","LessonLoop","music teachers","Lessons, makeups, recitals.","Recurring lessons with makeup credits.",19),
 ("tutoring","TutorSlots","tutors","Sessions parents can reschedule.","Tutoring booking with packages.",19),
 ("dance-studio","StudioSlots","dance studios","Recital season, organized.","Class enrollment and costume fees.",19),
 ("martial-arts","DojoBoard","martial arts schools","Belt tests without spreadsheets.","Memberships, attendance and testing lists.",19),
 ("yoga","MatSlots","yoga studios","Mats booked, waitlists moving.","Class booking with late-cancel rules.",19),
 ("pilates","ReformerBook","pilates studios","Reformers are scarce. Book them well.","Equipment-aware class booking.",19),
 ("gym","GymSlots","gyms","Classes capped, members happy.","Class caps and membership freezes.",29),
 ("crossfit","WodBoard","CrossFit boxes","WOD classes, capped right.","Class booking and waitlists.",19),
 ("climbing","WallSlots","climbing gyms","Peak hours, smoothed out.","Session booking and rental gear.",19),
 ("golf","TeeBoard","golf courses","Tee times without the phone.","Tee sheet with deposits and rain checks.",49),
 ("tennis","CourtBook","tennis clubs","Courts booked fairly.","Court reservations with member rules.",29),
 ("pickleball","PickleSlots","pickleball clubs","Open play, organized.","Court booking and ladder leagues.",19),
 ("bowling","LaneBook","bowling alleys","Lanes reserved, parties handled.","Lane booking with party packages.",29),
 ("escape-room","EscapeSlots","escape rooms","Rooms reset on schedule.","Room booking with reset buffers.",29),
 ("axe-throwing","AxeSlots","axe throwing venues","Lanes, waivers, leagues.","Lane booking with digital waivers.",29),
 ("pottery","KilnBoard","pottery studios","Kiln space, fairly shared.","Wheel booking and kiln firing queue.",19),
 ("art-classes","ArtSlots","art studios","Classes with supply lists.","Enrollment with materials fees.",19),
 ("cooking-classes","CookSlots","cooking schools","Classes that sell out cleanly.","Seat caps and dietary notes.",19),
 ("language-school","LangSlots","language schools","Cohorts that start on time.","Course enrollment and level placement.",19),
 ("driving-school","DriveSlots","driving schools","Cars, instructors, students — matched.","Lesson scheduling with vehicle assignment.",29),
 ("flight-school","FlightBoard","flight schools","Planes and instructors, deconflicted.","Aircraft and instructor scheduling.",49),
 ("boat-lessons","SailSlots","sailing schools","Wind windows, booked smart.","Lesson booking with weather holds.",29),
 ("surf-lessons","SurfSlots","surf schools","Swell-based scheduling.","Lesson booking tied to conditions.",19),
 ("ski-lessons","SkiSlots","ski schools","Instructors matched to levels.","Lesson booking with ability matching.",29),
 ("camp","CampBoard","summer camps","Camp weeks that fill fast.","Session enrollment and forms.",29),
 ("daycare","CareSlots","daycares","Waitlists parents trust.","Enrollment waitlists and tours.",29),
 ("preschool","TotBoard","preschools","Tours and enrollment, calm.","Tour booking and application queue.",19),
 ("clinic","ClinicSlots","clinics","Appointments without phone tag.","Booking with intake forms.",49),
 ("dentist","DentalSlots","dental offices","Chairs filled, recalls sent.","Booking and recall reminders.",49),
 ("optician","EyeSlots","opticians","Exams and fittings, synced.","Exam booking and frame pickup alerts.",29),
 ("pharmacy","RxReady","pharmacies","Refills ready when promised.","Refill requests and pickup alerts.",29),
 ("hearing","HearSlots","hearing clinics","Fittings and follow-ups.","Appointment and trial tracking.",29),
 ("funeral","FarewellBoard","funeral homes","Arrangements with dignity.","Service scheduling and flower orders.",49),
 ("cemetery","PlotBoard","cemeteries","Plots mapped and managed.","Plot inventory and service scheduling.",49),
 ("storage","UnitBoard","self-storage","Units rented online, finally.","Unit availability and move-in booking.",49),
 ("parking","ParkSlots","parking operators","Monthly parkers, managed.","Permit sales and spot assignments.",29),
 ("coworking","DeskSlots","coworking spaces","Desks and rooms, booked.","Hot desks and meeting rooms.",29),
 ("studio-rental","StudioTime","photo studios","Studio hours, sold by the hour.","Hourly studio rental with gear add-ons.",19),
 ("venue","VenueBoard","event venues","Dates held, deposits tracked.","Venue calendar with holds and contracts.",49),
 ("church","HallBook","churches","Hall bookings without conflicts.","Facility booking for congregations.",19),
 ("school-rental","GymRent","schools","Gym rentals, approved fast.","Facility requests and approvals.",19),
 ("farm-stand","StandDay","farm stands","Pre-orders for market day.","Market pre-orders and pickup.",19),
 ("honey","HiveBox","apiaries","Honey harvests, allocated.","Harvest subscriptions and pickup.",19),
 ("eggs","EggRoute","egg farms","Egg routes that run weekly.","Subscription routes and dozen counts.",19),
 ("dairy","MilkRoute","dairies","Milk delivery, modernized.","Bottle deposits and route days.",19),
 ("bakery-wholesale","WholesaleBake","wholesale bakeries","Cafe orders by cutoff, not text.","Wholesale order cutoffs and route sheets.",49),
 ("florist-wholesale","StemBoard","wholesale florists","Stems allocated before market opens.","Pre-orders and stem counts.",49),
 ("print-shop","PrintQueue","print shops","Jobs queued, proofs approved.","Print job intake and proof approval.",29),
 ("sign-shop","SignBoard","sign shops","Signs from quote to install.","Quote, proof and install scheduling.",29),
 ("embroidery","ThreadBoard","embroidery shops","Digitizing to delivery, tracked.","Job tracking with proof approval.",19),
 ("screen-print","InkQueue","screen printers","Screens, inks, deadlines.","Job board for print shops.",29),
 ("trophy","AwardBoard","trophy shops","Awards ready by game day.","Engraving orders and deadlines.",19),
 ("frame-shop","FrameBoard","frame shops","Custom frames, tracked.","Order tracking and pickup alerts.",19),
]

TEMPLATE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name} — for Shopify {audience}</title>
<meta name="description" content="{sub}">
<style>
:root{{--ink:#26201a;--paper:#faf7f2;--accent:#a34a24;--muted:#7a6a5c}}
*{{box-sizing:border-box}}body{{margin:0;font-family:Georgia,serif;color:var(--ink);background:var(--paper)}}
main{{max-width:820px;margin:0 auto;padding:64px 24px 96px}}
.eyebrow{{font-family:system-ui;letter-spacing:.18em;text-transform:uppercase;font-size:12px;color:var(--accent)}}
h1{{font-size:clamp(36px,6.5vw,62px);line-height:1.06;font-weight:500;margin:16px 0}}
.lede{{font-size:20px;line-height:1.6;color:#4a3b2e;max-width:620px}}
.price{{font-size:48px;margin:36px 0 4px}}.muted{{color:var(--muted)}}
form{{background:#fff;border:1px solid #eadfd2;border-radius:16px;padding:28px;display:grid;gap:14px;margin-top:36px}}
label{{font-family:system-ui;font-size:14px;display:grid;gap:6px}}
input{{padding:12px 14px;border:1px solid #d8c8b6;border-radius:10px;font-size:16px}}
button{{background:var(--accent);color:#fff;border:0;padding:15px;border-radius:999px;font-size:16px;font-weight:600;cursor:pointer}}
footer{{margin-top:72px;color:var(--muted);font-family:system-ui;font-size:14px}}
</style></head><body><main>
<p class="eyebrow">{name} for Shopify {audience}</p>
<h1>{headline}</h1>
<p class="lede">{sub} Set up in minutes, no developer needed, no plan tiers locking the good parts away.</p>
<p class="price">${price}<span class="muted" style="font-size:18px">/month flat</span></p>
<p class="lede">Waitlist shops get the first month free.</p>
<form class="waitlist">
<label>Email <input type="email" name="email" required placeholder="you@yourshop.com"></label>
<label>Shop name <input type="text" name="shop" required></label>
<label style="display:flex;gap:8px;align-items:center"><input type="checkbox" name="prepay" style="width:auto"> I'd prepay ${price} to lock in founding pricing</label>
<button type="submit">Get my first month free</button>
<p class="muted note" style="margin:0;font-family:system-ui;font-size:14px">One email when we launch. No spam.</p>
</form>
<footer>{name} · A Denny Made tool · <a href="../">All verticals</a></footer>
</main>
<script>
document.querySelector('.waitlist').addEventListener('submit', async (e) => {{
  e.preventDefault();
  const f = new FormData(e.target);
  const note = e.target.querySelector('.note');
  note.textContent = 'Sending…';
  try {{
    const r = await fetch('https://formsubmit.co/ajax/hi.iamdenny@gmail.com', {{
      method: 'POST', headers: {{'Content-Type':'application/json','Accept':'application/json'}},
      body: JSON.stringify({{email:f.get('email'), shop:f.get('shop'), prepay:f.get('prepay')?'yes':'no', _subject:'{name} waitlist signup'}})
    }});
    if (!r.ok) throw new Error(r.status);
    e.target.innerHTML = '<p style="font-size:20px;margin:0">You\\'re on the list. First month free, as promised.</p>';
  }} catch (err) {{ note.textContent = 'Something went wrong. Email hi.iamdenny@gmail.com and we\\'ll add you manually.'; }}
}});
</script></body></html>
"""

for slug, name, audience, headline, sub, price in NICHES:
    d = os.path.join(OUT, slug)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(TEMPLATE.format(name=name, audience=audience, headline=headline, sub=sub, price=price))

items = "\n".join(
    f'<li><a href="{slug}/">{name}</a> — for {audience} · ${price}/mo</li>'
    for slug, name, audience, *_ , price in [(n[0], n[1], n[2], n[5]) for n in NICHES]
)
index = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Denny Vertical Apps — Shopify tools by trade</title>
<style>body{{font-family:Georgia,serif;background:#faf7f2;color:#26201a;max-width:820px;margin:0 auto;padding:48px 24px}}
li{{margin:8px 0;font-size:18px}}a{{color:#a34a24}}</style></head><body>
<h1>Tools built for one trade at a time</h1>
<p>{len(NICHES)} vertical Shopify apps in validation. Join a waitlist — the ones shops actually want get built first.</p>
<ul>{items}</ul></body></html>"""
with open(os.path.join(OUT, "index.html"), "w") as f:
    f.write(index)

print(f"generated {len(NICHES)} landing pages")
