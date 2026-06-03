import json
import os
import random
from datetime import datetime
from typing import Any


class Database:
    def __init__(self, db_path: str = "akademi_data.json") -> None:
        self.db_path: str = os.path.join(os.path.dirname(__file__), db_path)
        self.data: dict[str, Any] = self._load()

    def _load(self) -> dict[str, Any]:
        if os.path.exists(self.db_path):
            try:
                with open(self.db_path, "r", encoding="utf-8") as f:
                    data: dict[str, Any] = json.load(f)
                changed = False
                changed |= self._ensure_fields(data)
                changed |= self._ensure_student_passwords(data)
                changed |= self._ensure_special_course(data)
                changed |= self._ensure_teachers(data)
                changed |= self._ensure_frozen_students(data)
                if changed:
                    self._save(data)
                return data
            except Exception:
                pass

        data = {
            "ogrenciler": [
                {"ad": "Dença", "email": "denca@gmail.com", "yas": 20, "tel": "0555 111 22 33",
                 "anne_tel": "0532 000 11 22", "baba_tel": "0544 999 88 77", "aldigi_kurslar": ["Python"], "sifre": "1234", "frozen": False},
                {"ad": "Ata", "email": "ata@gmail.com", "yas": 21, "tel": "0555 222 33 44",
                 "anne_tel": "0532 111 22 33", "baba_tel": "0544 888 77 66", "aldigi_kurslar": ["İngilizce"], "sifre": "1234", "frozen": False},
                {"ad": "Beyto", "email": "beyto@gmail.com", "yas": 19, "tel": "0555 333 44 55",
                 "anne_tel": "0532 222 33 44", "baba_tel": "0544 777 66 55", "aldigi_kurslar": ["Türkçe"], "sifre": "1234", "frozen": False},
                {"ad": "Cem", "email": "cem@gmail.com", "yas": 22, "tel": "0555 444 55 66",
                 "anne_tel": "0532 333 44 55", "baba_tel": "0544 666 55 44", "aldigi_kurslar": ["Veri Bilimi"], "sifre": "1234", "frozen": False},
                {"ad": "Furkan", "email": "furkan@gmail.com", "yas": 20, "tel": "0555 555 66 77",
                 "anne_tel": "0532 444 55 66", "baba_tel": "0544 555 44 33", "aldigi_kurslar": ["Web Tasarım"], "sifre": "1234", "frozen": False},
                {"ad": "Muhammed", "email": "muhammed@gmail.com", "yas": 21, "tel": "0555 666 77 88",
                 "anne_tel": "0532 555 66 77", "baba_tel": "0544 444 33 22", "aldigi_kurslar": ["AI"], "sifre": "1234", "frozen": False},
            ],
            "kurslar": [],
            "sikayetler": [],
            "hocalar": [],
        }
        data["kurslar"] = self._create_default_kurslar()
        data["hocalar"] = self._create_default_hocalar()
        self._save(data)
        return data

    def _ensure_fields(self, data: dict[str, Any]) -> bool:
        changed = False
        for key in ("ogrenciler", "kurslar", "sikayetler", "hocalar"):
            if key not in data:
                data[key] = []
                changed = True
        return changed

    def _ensure_student_passwords(self, data: dict[str, Any]) -> bool:
        changed = False
        for ogr in data.get("ogrenciler", []):
            if "sifre" not in ogr:
                ogr["sifre"] = "1234"
                changed = True
        return changed

    def _ensure_frozen_students(self, data: dict[str, Any]) -> bool:
        changed = False
        for ogr in data.get("ogrenciler", []):
            if "frozen" not in ogr:
                ogr["frozen"] = False
                changed = True
        return changed

    def _ensure_special_course(self, data: dict[str, Any]) -> bool:
        if not any(k.get("ad") == "Beşiktaş Tarihi" for k in data["kurslar"]):
            data["kurslar"].append({
                "ad": "Beşiktaş Tarihi",
                "egitmen": "Erdem KRAL",
                "puan": "4.9 ⭐",
                "gun": "Cumartesi",
                "saat": "14:00",
                "aciklama": "Beşiktaş JK'nin tarihini, başarılarını ve önemli anlarını detaylıca inceleyeceğiz. Taraftarlık ve kulüp kültürü üzerine derinlemesine tartışmalar yapılacak.",
            })
            return True
        return False

    def _ensure_teachers(self, data: dict[str, Any]) -> bool:
        if not data.get("hocalar"):
            data["hocalar"] = self._create_default_hocalar()
            return True
        return False

    def _create_default_kurslar(self) -> list[dict[str, Any]]:
        gunler = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
        saatler = ["09:00", "11:00", "14:00", "16:00", "19:00", "21:00"]
        hocalar = ["Hoca Alex", "Hoca Faruk", "Hoca Maria", "Hoca Can", "Hoca Zeynep"]
        konular = ["Yazılım", "Tasarım", "Finans", "Müzik", "Dil", "Pazarlama", "Mutfak", "Yapay Zeka"]
        aciklamalar = [
            "Bu kurs, temel programlama becerilerini geliştirmeye odaklanır. Python dilini kullanarak algoritmalar ve veri yapıları öğrenilecek.",
            "Grafik tasarım araçları ve tekniklerini öğrenin. Photoshop, Illustrator gibi programlarla pratik yapın.",
            "Finansal analiz ve yatırım stratejileri üzerine kapsamlı eğitim. Piyasa trendlerini anlamak için gerekli araçlar.",
            "Müzik teorisi ve enstrüman çalma teknikleri. Müzik üretimi ve düzenleme üzerine pratik dersler.",
            "Dil öğrenme yöntemleri ve pratikleri. Konuşma, yazma ve dinleme becerilerini geliştirecek interaktif dersler.",
            "Pazarlama stratejileri ve dijital pazarlama araçları. Marka yönetimi ve tüketici davranışları üzerine derinlemesine bilgi.",
            "Yemek pişirme teknikleri ve mutfak sanatları. Farklı kültürlerin yemeklerini öğrenin ve pratik yapın.",
            "Yapay zeka ve makine öğrenmesi temelleri. Algoritmalar ve uygulamalar üzerine pratik projeler.",
        ]

        kurslar: list[dict[str, Any]] = []
        for i in range(40):
            kurslar.append({
                "ad": f"{random.choice(konular)} Eğitimi #{i+1}",
                "egitmen": random.choice(hocalar),
                "puan": f"{random.uniform(4.5, 5.0):.1f} ⭐",
                "gun": random.choice(gunler),
                "saat": random.choice(saatler),
                "aciklama": random.choice(aciklamalar),
            })

        kurslar.append({
            "ad": "Beşiktaş Tarihi",
            "egitmen": "Erdem KRAL",
            "puan": "4.9 ⭐",
            "gun": "Cumartesi",
            "saat": "14:00",
            "aciklama": "Beşiktaş JK'nin tarihini, başarılarını ve önemli anlarını detaylıca inceleyeceğiz. Taraftarlık ve kulüp kültürü üzerine derinlemesine tartışmalar yapılacak.",
        })
        return kurslar

    def _create_default_hocalar(self) -> list[dict[str, Any]]:
        hocalar = ["Hoca Alex", "Hoca Faruk", "Hoca Maria", "Hoca Can", "Hoca Zeynep"]
        return [{"ad": h, "maas": random.randint(5000, 15000)} for h in hocalar]

    def _save(self, data: dict[str, Any]) -> None:
        with open(self.db_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def save(self) -> None:
        self._save(self.data)

    def get_ogrenciler(self) -> list[dict[str, Any]]:
        return self.data["ogrenciler"]

    def get_kurslar(self) -> list[dict[str, Any]]:
        return self.data["kurslar"]

    def get_sikayetler(self) -> list[dict[str, Any]]:
        return self.data["sikayetler"]

    def get_hocalar(self) -> list[dict[str, Any]]:
        return self.data["hocalar"]

    def add_sikayet(self, ogrenci: str, metin: str) -> None:
        self.data["sikayetler"].append({
            "ogrenci": ogrenci,
            "metin": metin,
            "tarih": datetime.now().strftime("%d.%m.%Y %H:%M"),
        })
        self.save()

    def validate_student_password(self, ogrenci: str, sifre: str) -> bool:
        for o in self.data["ogrenciler"]:
            if (
                o["ad"].lower() == ogrenci.lower()
                and o.get("sifre") == sifre
                and not o.get("frozen", False)
            ):
                return True
        return False

    def reset_password(self, ogrenci: str, email: str, yeni_sifre: str) -> bool:
        for o in self.data["ogrenciler"]:
            if o["ad"].lower() == ogrenci.lower() and o["email"].lower() == email.lower():
                if o.get("frozen", False):
                    return False
                o["sifre"] = yeni_sifre
                self.save()
                return True
        return False

    def register_course(self, ogrenci: str, kurs_adi: str) -> bool:
        for o in self.data["ogrenciler"]:
            if o["ad"].lower() == ogrenci.lower() and not o.get("frozen", False):
                if kurs_adi not in o["aldigi_kurslar"]:
                    o["aldigi_kurslar"].append(kurs_adi)
                    self.save()
                    return True
                return False
        return False

    def remove_course(self, ogrenci: str, kurs_adi: str) -> bool:
        for o in self.data["ogrenciler"]:
            if o["ad"].lower() == ogrenci.lower():
                if kurs_adi in o["aldigi_kurslar"]:
                    o["aldigi_kurslar"].remove(kurs_adi)
                    self.save()
                    return True
                return False
        return False

    def freeze_student(self, ogrenci: str) -> bool:
        for o in self.data["ogrenciler"]:
            if o["ad"].lower() == ogrenci.lower():
                o["frozen"] = True
                self.save()
                return True
        return False

    def unfreeze_student(self, ogrenci: str) -> bool:
        for o in self.data["ogrenciler"]:
            if o["ad"].lower() == ogrenci.lower():
                o["frozen"] = False
                self.save()
                return True
        return False

    def delete_student(self, ogrenci: str) -> bool:
        self.data["ogrenciler"] = [
            o for o in self.data["ogrenciler"] if o["ad"].lower() != ogrenci.lower()
        ]
        self.save()
        return True

    def update_teacher_salary(self, hoca: str, yeni_maas: int) -> bool:
        for h in self.data["hocalar"]:
            if h["ad"].lower() == hoca.lower():
                h["maas"] = yeni_maas
                self.save()
                return True
        return False

    def get_total_students(self) -> int:
        return len([o for o in self.data["ogrenciler"] if not o.get("frozen", False)])

    def get_most_popular_course(self) -> str:
        kurs_counts: dict[str, int] = {}
        for o in self.data["ogrenciler"]:
            if not o.get("frozen", False):
                for k in o["aldigi_kurslar"]:
                    kurs_counts[k] = kurs_counts.get(k, 0) + 1
        if kurs_counts:
            return max(kurs_counts, key=lambda key: kurs_counts[key])
        return "Yok"
