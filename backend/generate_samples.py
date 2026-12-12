import os
from PIL import Image, ImageDraw, ImageFont
import numpy as np

def create_synthetic_samples(output_dir: str):
    os.makedirs(output_dir, exist_ok=True)
    
    try:
        font_large = ImageFont.truetype("arial.ttf", 26)
        font_mid = ImageFont.truetype("arial.ttf", 18)
        font_small = ImageFont.truetype("arial.ttf", 14)
        font_bold = ImageFont.truetype("arialbd.ttf", 18)
    except Exception:
        font_large = font_mid = font_small = font_bold = ImageFont.load_default()

    # -------------------------------------------------------------
    # SAMPLE 1: Forged Fire Safety NOC (Photoshop Spliced Expiry Date)
    # -------------------------------------------------------------
    w, h = 900, 1200
    img1 = Image.new("RGB", (w, h), color=(250, 249, 245))
    d1 = ImageDraw.Draw(img1)
    
    d1.rectangle([(30, 30), (w - 30, h - 30)], outline=(120, 110, 95), width=2)
    d1.rectangle([(36, 36), (w - 36, h - 36)], outline=(180, 170, 155), width=1)
    
    d1.text((160, 65), "OFFICE OF THE CHIEF FIRE OFFICER", fill=(20, 30, 60), font=font_large)
    d1.text((180, 105), "MUNICIPAL FIRE BRIGADE HEADQUARTERS, PUNE", fill=(60, 70, 90), font=font_mid)
    d1.text((220, 135), "Government of Maharashtra | Regulatory Safety Bureau", fill=(100, 110, 120), font=font_small)
    d1.line([(60, 165), (w - 60, 165)], fill=(150, 40, 40), width=3)
    
    d1.text((60, 195), "Certificate No: PMC/FIRE/2023/NOC-9921", fill=(30, 30, 30), font=font_bold)
    d1.text((540, 195), "Date of Original Issue: 15-Mar-2023", fill=(70, 70, 70), font=font_mid)
    
    body_text = (
        "THIS IS TO CERTIFY that the educational institution building premises owned and operated by\n"
        "Shri Chhatrapati Educational Trust, situated at Survey No. 42/1A, Kothrud, Pune - 411038,\n"
        "was physically inspected by our Fire Prevention Wing on 12-Mar-2023 in accordance with the\n"
        "National Building Code of India (Part IV) and Maharashtra Fire Prevention & Life Safety Act.\n\n"
        "The building features: Emergency Staircases (2), Wet Risers, Automatic Sprinklers in Labs,\n"
        "and 25,000 Liters Underground Static Fire Tank with booster pump of 2280 LPM capacity.\n\n"
        "Approved Total Built-up Area Inspected: 11,250.00 Square Meters."
    )
    d1.text((60, 250), body_text, fill=(40, 40, 40), font=font_mid, spacing=8)
    
    # Tampered Box (The Expiry Date altered with Photoshop/Canva artifact)
    d1.rectangle([(55, 520), (845, 620)], fill=(245, 242, 235), outline=(180, 160, 140), width=1)
    d1.text((75, 540), "STATUTORY VALIDITY STATUS & CONDITIONS:", fill=(140, 30, 30), font=font_bold)
    d1.text((75, 570), "This No-Objection Certificate shall remain legally in effect until:", fill=(40, 40, 40), font=font_mid)
    
    # Injected forged date (looks visibly altered in font and compression)
    d1.rectangle([(530, 560), (730, 600)], fill=(255, 255, 255), outline=(200, 50, 50), width=2)
    d1.text((545, 568), "31-03-2026", fill=(10, 10, 10), font=font_large)
    
    # Stamp and Signature
    d1.ellipse([(100, 800), (280, 980)], outline=(30, 60, 140), width=4)
    d1.text((130, 850), "CHIEF FIRE\nOFFICER\nPMC PUNE", fill=(30, 60, 140), font=font_bold)
    
    d1.line([(600, 930), (800, 930)], fill=(40, 40, 40), width=2)
    d1.text((600, 945), "Chief Fire Officer\nPune Municipal Corporation", fill=(40, 40, 40), font=font_mid)
    
    # Add localized high-frequency noise and re-compression artifact in date region (y: 560-600, x: 530-730)
    arr1 = np.array(img1)
    noise = np.random.normal(0, 16, arr1[560:600, 530:730].shape).astype(np.int16)
    arr1[560:600, 530:730] = np.clip(arr1[560:600, 530:730].astype(np.int16) + noise, 0, 255).astype(np.uint8)
    img1 = Image.fromarray(arr1)
    
    sample1_path = os.path.join(output_dir, "sample1_fire_noc_forged.png")
    img1.save(sample1_path, "PNG")

    # -------------------------------------------------------------
    # SAMPLE 2: Reused Land Deed (Perceptual Hash & Cloned Seal Match)
    # -------------------------------------------------------------
    img2 = Image.new("RGB", (w, h), color=(253, 251, 244))
    d2 = ImageDraw.Draw(img2)
    d2.rectangle([(30, 30), (w - 30, h - 30)], outline=(110, 95, 75), width=3)
    
    d2.text((100, 65), "STATE REVENUE AND DISASTER MANAGEMENT DEPT.", fill=(20, 40, 30), font=font_large)
    d2.text((130, 105), "OFFICE OF THE SUB-DIVISIONAL MAGISTRATE / TEHSILDAR", fill=(50, 60, 50), font=font_mid)
    d2.text((180, 135), "Order of Agricultural Land Conversion & Contiguity Certificate", fill=(90, 100, 90), font=font_small)
    d2.line([(60, 165), (w - 60, 165)], fill=(40, 90, 50), width=3)
    
    d2.text((60, 195), "Mutation Order No: REV/LAND/2022/TC-881", fill=(30, 30, 30), font=font_bold)
    d2.text((580, 195), "Date of Registry: 08-Aug-2022", fill=(70, 70, 70), font=font_mid)
    
    land_text = (
        "WHEREAS an application was received from Saraswati Educational Society requesting conversion of\n"
        "Agricultural Land bearing Gat / Survey No. 104/2B & 104/3A, situated at Wagholi, Taluka Haveli.\n\n"
        "Upon physical inspection by the Circle Officer and scrutiny of Town Planning Master Plan 2031,\n"
        "it is hereby certified that the land parcel constitutes a SINGLE CONTIGUOUS PLOT of:\n\n"
        "Total Certified Land Area: 1.85 ACRES (Urban Commercial Zone)\n\n"
        "CONDITION: The title deed is non-transferable and encumbrance-free for academic usage."
    )
    d2.text((60, 250), land_text, fill=(40, 40, 40), font=font_mid, spacing=8)
    
    d2.ellipse([(120, 750), (300, 930)], outline=(40, 70, 150), width=5)
    d2.text((150, 810), "TEHSILDAR\nHAVELI PUNE", fill=(40, 70, 150), font=font_bold)
    
    d2.line([(580, 890), (780, 890)], fill=(40, 40, 40), width=2)
    d2.text((580, 905), "Sub-Divisional Officer\nRevenue Division, Pune", fill=(40, 40, 40), font=font_mid)
    
    sample2_path = os.path.join(output_dir, "sample2_land_deed_reused.png")
    img2.save(sample2_path, "PNG")

    # -------------------------------------------------------------
    # SAMPLE 3: Architect Plan Built-up Area Deficit
    # -------------------------------------------------------------
    img3 = Image.new("RGB", (w, h), color=(248, 250, 252))
    d3 = ImageDraw.Draw(img3)
    d3.rectangle([(30, 30), (w - 30, h - 30)], outline=(70, 90, 110), width=2)
    
    d3.text((80, 65), "COUNCIL OF ARCHITECTURE - STRUCTURAL AUDIT SHEET", fill=(20, 35, 60), font=font_large)
    d3.text((140, 105), "COMPREHENSIVE BUILT-UP AREA & CADRE NORMS APPRAISAL", fill=(70, 85, 110), font=font_mid)
    d3.line([(60, 150), (w - 60, 150)], fill=(30, 60, 120), width=2)
    
    plan_text = (
        "Project: Apex Institute of Technology & Management Campus Expansion\n"
        "Architectural Registration Number: CA/2021/INVALID_FORMAT\n"
        "Survey Coordinates: 18.5204 N, 73.8567 E\n\n"
        "SUMMARY OF COVERED BUILT-UP AREAS AS PER APPROVED DRAWING:\n"
        "------------------------------------------------------------------------------------\n"
        "1. Instructional Area (Classrooms, Tutorial Rooms, Drawing Hall):   5,800.00 sq. m\n"
        "2. Administrative Area (Principal, Faculty Cabins, Boardroom):       1,450.00 sq. m\n"
        "3. Amenities Area (Cafeteria, Auditorium, Medical Room, Gym):        1,900.00 sq. m\n"
        "4. Circulation & Common Service Duct Areas:                         2,100.00 sq. m\n"
        "------------------------------------------------------------------------------------\n"
        "TOTAL PHYSICAL BUILT-UP AREA CERTIFIED:                           11,250.00 sq. m\n\n"
        "NOTE: Web Form Portal Submission Declares: 15,000.00 sq. m (Shortfall: 3,750 sq. m)"
    )
    d3.text((60, 190), plan_text, fill=(40, 40, 40), font=font_mid, spacing=10)
    
    sample3_path = os.path.join(output_dir, "sample3_blueprint_deficit.png")
    img3.save(sample3_path, "PNG")

    # -------------------------------------------------------------
    # SAMPLE 4: Fully Compliant Clean EoA Certificate
    # -------------------------------------------------------------
    img4 = Image.new("RGB", (w, h), color=(252, 252, 250))
    d4 = ImageDraw.Draw(img4)
    d4.rectangle([(30, 30), (w - 30, h - 30)], outline=(50, 110, 60), width=3)
    
    d4.text((70, 65), "MUNICIPAL CORPORATION FIRE & DISASTER SAFETY BUREAU", fill=(20, 60, 30), font=font_large)
    d4.text((120, 105), "CERTIFICATE OF FIRE SAFETY COMPLIANCE & LIFE SAFETY AUDIT", fill=(60, 90, 70), font=font_mid)
    d4.line([(60, 150), (w - 60, 150)], fill=(40, 120, 60), width=3)
    
    d4.text((60, 180), "Registration: DIS/FIRE/2024/VERIFIED-1092", fill=(30, 30, 30), font=font_bold)
    d4.text((580, 180), "Issue Date: 10-Jul-2024", fill=(60, 60, 60), font=font_mid)
    
    clean_text = (
        "This is to verify that Sahyadri College of Engineering, Pune,\n"
        "has completed full physical fire drills, riser pressure audits, and structural stability audits.\n\n"
        "Certified Built-Up Area: 14,850.00 Square Meters (Declared on Web Portal: 14,800.00 sq. m)\n"
        "Licensed Architect COA Number: CA/2012/58912 (Active & Verified in COA Council Database)\n\n"
        "STATUTORY VALIDITY PERIOD:\n"
        "This certificate is fully valid through: 31-DEC-2025 (Exceeds AICTE APH Session June 2025 mandate)\n\n"
        "Status: UNCONDITIONAL REGULATORY CLEARANCE GRANTED."
    )
    d4.text((60, 240), clean_text, fill=(30, 30, 30), font=font_mid, spacing=10)
    
    d4.ellipse([(100, 780), (280, 960)], outline=(40, 120, 60), width=4)
    d4.text((130, 840), "DIGILOCKER\nVERIFIED SEAL\n2024", fill=(40, 120, 60), font=font_bold)
    
    sample4_path = os.path.join(output_dir, "sample4_clean_eoa.png")
    img4.save(sample4_path, "PNG")
    
    print("Successfully generated all 4 synthetic test certificates in:", output_dir)

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "samples")
    create_synthetic_samples(out)
