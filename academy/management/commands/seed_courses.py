from django.core.management.base import BaseCommand
from academy.models import Course


class Command(BaseCommand):
    help = "Create the two SV Mehendi Academy flagship courses."

    def handle(self, *args, **options):
        courses = [
            {
                "title": "Mehendi Mixology Masterclass",
                "level": "beginner",
                "short_description": (
                    "Learn to prepare consistent, natural henna paste and professional cones "
                    "with confidence."
                ),
                "description": """MASTER THE ART OF HENNA MIXOLOGY

Learn the process behind a smooth, workable henna paste, from choosing ingredients to filling and storing cones.

MODULE 1 — Understanding Henna
• Natural henna powder: quality, freshness and safe sourcing
• Understanding ingredients and essential oils
• Tools, hygiene and workspace preparation

MODULE 2 — The Mixing Process
• Sieving and preparing henna powder
• Liquid selection and gradual mixing
• Understanding paste texture and consistency
• Safe handling and ingredient awareness

MODULE 3 — Dye Release
• What dye release means
• Resting time and environmental factors
• How to assess paste readiness
• Common dye-release mistakes

MODULE 4 — Perfect Paste Consistency
• Testing smoothness and flow
• Adjusting thick or runny paste
• Straining and removing lumps
• Troubleshooting common paste problems

MODULE 5 — Cone Making
• Choosing cone material and size
• Filling cones without air gaps
• Sealing, cutting and testing the cone
• Storage, labelling and shelf-life basics

PRACTICAL OUTCOME
By the end, students should be able to prepare, test, fill and store henna cones consistently. Always patch-test products and use skin-safe ingredients; avoid black henna and unknown additives.""",
                "price": "1499.00",
                "duration": "Self-paced recorded lessons",
            },
            {
                "title": "Beginner to Advanced Henna Artist",
                "level": "beginner",
                "short_description": (
                    "Progress step by step from basic strokes to detailed bridal and professional "
                    "henna designs."
                ),
                "description": """FROM FIRST STROKE TO PROFESSIONAL HENNA ARTIST

A structured drawing course designed to build control, confidence, design flow and professional presentation.

BEGINNER LEVEL

MODULE 1 — Getting Started
• Tools, cone grip and posture
• Pressure control and line consistency
• Practice setup and daily exercises

MODULE 2 — Basic Strokes and Shapes
• Straight lines, dots, curves and spirals
• Leaves, petals and simple flowers
• Teardrops, paisley basics and borders

INTERMEDIATE LEVEL

MODULE 3 — Core Design Elements
• Arabic flow and spacing
• Mandalas and circular patterns
• Floral vines, paisleys and fillers
• Finger patterns and back-hand layouts

MODULE 4 — Composition and Practice
• Connecting motifs into a complete design
• Balance, negative space and symmetry
• Improving neatness, speed and confidence

ADVANCED LEVEL

MODULE 5 — Intricate Henna Techniques
• Fine detailing and layered patterns
• Dense and open-fill combinations
• Complex floral and geometric compositions

MODULE 6 — Bridal Mehendi
• Front-hand and back-hand composition
• Full-hand and feet design planning
• Personalised bridal elements
• Consistency across both hands

PROFESSIONAL LEVEL

MODULE 7 — Working with Clients
• Consultation and design selection
• Time planning and appointment preparation
• Portfolio photography and presentation
• Pricing, client communication and aftercare guidance

PRACTICAL OUTCOME
Students build a portfolio of practice designs and progress toward planning and executing complete occasion and bridal layouts. Skill improves through regular drawing practice and feedback.""",
                "price": "2999.00",
                "duration": "Self-paced recorded lessons",
            },
        ]

        for item in courses:
            obj, created = Course.objects.update_or_create(
                slug=item["title"].lower().replace(" ", "-").replace("—", "").strip("-"),
                defaults=item,
            )
            action = "Created" if created else "Updated"
            self.stdout.write(self.style.SUCCESS(f"{action}: {obj.title}"))
