from lunar_python import Solar, Lunar, EightChar
from datetime import datetime

class BaZiCalculator:
    # Translation Dictionaries
    STEMS_TRANSLATION = {
        "甲": {"py": "Jia", "en": "Yang Wood"},
        "乙": {"py": "Yi", "en": "Yin Wood"},
        "丙": {"py": "Bing", "en": "Yang Fire"},
        "丁": {"py": "Ding", "en": "Yin Fire"},
        "戊": {"py": "Wu", "en": "Yang Earth"},
        "己": {"py": "Ji", "en": "Yin Earth"},
        "庚": {"py": "Geng", "en": "Yang Metal"},
        "辛": {"py": "Xin", "en": "Yin Metal"},
        "壬": {"py": "Ren", "en": "Yang Water"},
        "癸": {"py": "Gui", "en": "Yin Water"}
    }
    
    BRANCHES_TRANSLATION = {
        "子": {"py": "Zi", "en": "Rat", "element": "Water"},
        "丑": {"py": "Chou", "en": "Ox", "element": "Earth"},
        "寅": {"py": "Yin", "en": "Tiger", "element": "Wood"},
        "卯": {"py": "Mao", "en": "Rabbit", "element": "Wood"},
        "辰": {"py": "Chen", "en": "Dragon", "element": "Earth"},
        "巳": {"py": "Si", "en": "Snake", "element": "Fire"},
        "午": {"py": "Wu", "en": "Horse", "element": "Fire"},
        "未": {"py": "Wei", "en": "Goat", "element": "Earth"},
        "申": {"py": "Shen", "en": "Monkey", "element": "Metal"},
        "酉": {"py": "You", "en": "Rooster", "element": "Metal"},
        "戌": {"py": "Xu", "en": "Dog", "element": "Earth"},
        "亥": {"py": "Hai", "en": "Pig", "element": "Water"}
    }
    
    ZODIAC_TRANSLATION = {
        "鼠": "Rat", "牛": "Ox", "虎": "Tiger", "兔": "Rabbit",
        "龙": "Dragon", "蛇": "Snake", "马": "Horse", "羊": "Goat",
        "猴": "Monkey", "鸡": "Rooster", "狗": "Dog", "猪": "Pig"
    }

    def __init__(self):
        pass

    def get_hidden_stems(self, zhi_str):
        # Manual mapping if library access is difficult
        # Standard Hidden Stems (Zhi -> Gan list)
        hidden_map = {
            "子": ["癸"], "丑": ["己", "癸", "辛"], "寅": ["甲", "丙", "戊"],
            "卯": ["乙"], "辰": ["戊", "乙", "癸"], "巳": ["丙", "戊", "庚"],
            "午": ["丁", "己"], "未": ["己", "丁", "乙"], "申": ["庚", "壬", "戊"],
            "酉": ["辛"], "戌": ["戊", "辛", "丁"], "亥": ["壬", "甲"]
        }
        return hidden_map.get(zhi_str, [])

    def get_zodiac_en(self, zodiac_zh):
        return self.ZODIAC_TRANSLATION.get(zodiac_zh, zodiac_zh)

    def get_stem_info(self, stem):
        return self.STEMS_TRANSLATION.get(stem, {"py": stem, "en": stem})

    def get_branch_info(self, branch):
        return self.BRANCHES_TRANSLATION.get(branch, {"py": branch, "en": branch})

    def get_element_for_gan(self, gan):
        """Get Five Element for a Heavenly Stem"""
        gan_map = {
            "甲": "Wood", "乙": "Wood",
            "丙": "Fire", "丁": "Fire",
            "戊": "Earth", "己": "Earth",
            "庚": "Metal", "辛": "Metal",
            "壬": "Water", "癸": "Water"
        }
        return gan_map.get(gan, "")

    def get_element_for_zhi(self, zhi):
        """Get Five Element for an Earthly Branch"""
        zhi_map = {
            "寅": "Wood", "卯": "Wood",
            "巳": "Fire", "午": "Fire",
            "辰": "Earth", "戌": "Earth", "丑": "Earth", "未": "Earth",
            "申": "Metal", "酉": "Metal",
            "亥": "Water", "子": "Water"
        }
        return zhi_map.get(zhi, "")

    def get_ten_god_for_stem(self, day_stem, other_stem, bazi):
        """Get Ten God for a specific stem relative to Day Master"""
        # Using the library's method to get the Ten God relationship
        # This is a simplified approach - ideally we'd calculate based on Yin/Yang and element relationships
        # For now, we'll use the existing calculation but make it work for individual stems
        
        # Map to get the shi shen (Ten God) name
        gods_map = {
            "正印": "Direct Resource (DR) 正印",
            "偏印": "Indirect Resource (IR) 偏印",
            "正官": "Direct Officer (DO) 正官",
            "七杀": "Seven Killings (7K) 七杀",
            "正财": "Direct Wealth (DW) 正财",
            "偏财": "Indirect Wealth (IW) 偏财",
            "食神": "Eating God (EG) 食神",
            "伤官": "Hurting Officer (HO) 伤官",
            "比肩": "Friend (F) 比肩",
            "劫财": "Rob Wealth (RW) 劫财"
        }
        
        # If it's the day stem itself, return Day Master
        if other_stem == day_stem:
            return "Day Master 日主"
        
        # Otherwise, use a lookup (this is simplified - in production you'd calculate based on elements)
        # For now, return empty as we'll use the library's calculation
        return ""

    def calculate_gua(self, year, gender):
        # Calculate Life Gua (Ming Gua)
        # Formula:
        # Male: 11 - (sum of digits of year until single digit)
        # Female: (sum of digits of year until single digit) + 4
        # Note: This is simplified. Proper calculation uses lunar year.
        # We will use the year provided (assuming it's close enough or we use lunar year)
        
        # Sum digits function
        def sum_digits(n):
            s = 0
            while n > 0 or s > 9:
                if n == 0:
                    n = s
                    s = 0
                s += n % 10
                n //= 10
            return s

        y_sum = sum_digits(year)
        
        if gender == 1: # Male
            gua = 11 - y_sum
            if gua > 9: gua -= 9
            if gua == 0: gua = 9 # Should not happen with 11-y_sum unless y_sum is 2 (11-2=9) wait. 
            # If y_sum is 2, 11-2=9. If y_sum is 5, 11-5=6.
            # If result is 5, usually replaced by 2 (Kun) for Male, 8 (Gen) for Female in some systems, or 5 is center.
            # Standard: 5 Male -> 2, 5 Female -> 8.
        else: # Female
            gua = y_sum + 4
            if gua > 9: gua -= 9
        
        if gua == 5:
            return 2 if gender == 1 else 8
            
        return gua

    def get_gua_info(self, gua):
        gua_map = {
            1: "1 坎 (Kan - Water)",
            2: "2 坤 (Kun - Earth)",
            3: "3 震 (Zhen - Wood)",
            4: "4 巽 (Xun - Wood)",
            6: "6 乾 (Qian - Metal)",
            7: "7 兑 (Dui - Metal)",
            8: "8 艮 (Gen - Earth)",
            9: "9 离 (Li - Fire)"
        }
        return gua_map.get(gua, str(gua))


    def calculate_main_structure(self, bazi):
        """
        Calculate the Main Structure (命格) based on the Month Branch's main qi (hidden stem).
        In BaZi, the Month Branch (月令) is the most important for determining life structure.
        The main qi is the first (strongest) hidden stem of the Month Branch.
        """
        # Get Month Branch's hidden stems Ten Gods
        # The first one is the main qi (本气), which determines the structure
        month_branch_gods = bazi.getMonthShiShenZhi()
        
        # Use the main qi (first hidden stem) of Month Branch
        main_god = month_branch_gods[0] if month_branch_gods and len(month_branch_gods) > 0 else None
        
        if main_god:
            # Translate to English
            gods_map = {
                "正印": "Direct Resource 正印",
                "偏印": "Indirect Resource 偏印",
                "正官": "Direct Officer 正官",
                "七杀": "Seven Killings 七杀",
                "正财": "Direct Wealth 正财",
                "偏财": "Indirect Wealth 偏财",
                "食神": "Eating God 食神",
                "伤官": "Hurting Officer 伤官",
                "比肩": "Friend 比肩",
                "劫财": "Rob Wealth 劫财"
            }
            return gods_map.get(main_god, main_god)
        
        return "Unknown 未知"

    def calculate_special_stars(self, day_stem, year_branch, day_branch):
        """
        Calculate Special Stars (神煞) based on Day Stem and branches.
        Simplified implementation of common stars.
        """
        # Nobleman (天乙贵人) lookup based on Day Stem
        nobleman_map = {
            "甲": ["丑", "未"], "乙": ["子", "申"], "丙": ["亥", "酉"], "丁": ["亥", "酉"],
            "戊": ["丑", "未"], "己": ["子", "申"], "庚": ["丑", "未"], "辛": ["寅", "午"],
            "壬": ["卯", "巳"], "癸": ["卯", "巳"]
        }
        
        # Sky Horse (驿马) based on Year/Day Branch
        sky_horse_map = {
            "寅": "申", "午": "寅", "戌": "申",
            "申": "寅", "子": "寅", "辰": "寅",
            "巳": "亥", "酉": "巳", "丑": "巳",
            "亥": "巳", "卯": "巳", "未": "巳"
        }
        
        # Peach Blossom (桃花) based on Year/Day Branch
        peach_blossom_map = {
            "寅": "卯", "午": "卯", "戌": "卯",
            "申": "酉", "子": "酉", "辰": "酉",
            "巳": "午", "酉": "午", "丑": "午",
            "亥": "子", "卯": "子", "未": "子"
        }
        
        # Intelligence Star (文昌) based on Day Stem
        intelligence_map = {
            "甲": "巳", "乙": "午", "丙": "申", "丁": "酉",
            "戊": "申", "己": "酉", "庚": "亥", "辛": "子",
            "壬": "寅", "癸": "卯"
        }
        
        # Solitary (孤辰) and Lonesome (寡宿) based on Year Branch
        solitary_map = {
            "寅": "巳", "午": "巳", "戌": "巳",
            "申": "巳", "子": "巳", "辰": "巳",
            "巳": "寅", "酉": "寅", "丑": "寅",
            "亥": "寅", "卯": "寅", "未": "寅"
        }
        
        lonesome_map = {
            "寅": "丑", "午": "丑", "戌": "丑",
            "申": "戌", "子": "戌", "辰": "戌",
            "巳": "辰", "酉": "辰", "丑": "辰",
            "亥": "戌", "卯": "戌", "未": "戌"
        }
        
        return {
            "nobleman": ", ".join([f"{v} {self.get_branch_info(v)['py']}" for v in nobleman_map.get(day_stem, ["-"])]),
            "sky_horse": f"{sky_horse_map.get(year_branch, '-')} {self.get_branch_info(sky_horse_map.get(year_branch, '-'))['py'] if sky_horse_map.get(year_branch) else ''}",
            "peach_blossom": f"{peach_blossom_map.get(year_branch, '-')} {self.get_branch_info(peach_blossom_map.get(year_branch, '-'))['py'] if peach_blossom_map.get(year_branch) else ''}",
            "intelligence": f"{intelligence_map.get(day_stem, '-')} {self.get_branch_info(intelligence_map.get(day_stem, '-'))['py'] if intelligence_map.get(day_stem) else ''}",
            "solitary": f"{solitary_map.get(year_branch, '-')} {self.get_branch_info(solitary_map.get(year_branch, '-'))['py'] if solitary_map.get(year_branch) else ''}",
            "lonesome": f"{lonesome_map.get(year_branch, '-')} {self.get_branch_info(lonesome_map.get(year_branch, '-'))['py'] if lonesome_map.get(year_branch) else ''}"
        }

    def calculate(self, year, month, day, hour, minute=0, gender=1):
        """
        Calculate BaZi chart.
        gender: 1 for Male, 0 for Female (used for Luck Pillars direction)
        """
        # Create Solar date
        solar = Solar.fromYmdHms(year, month, day, hour, minute, 0)
        lunar = solar.getLunar()
        
        # Get 4 Pillars (GanZhi)
        year_pillar = lunar.getYearInGanZhi()
        month_pillar = lunar.getMonthInGanZhi()
        day_pillar = lunar.getDayInGanZhi()
        hour_pillar = lunar.getTimeInGanZhi()
        
        # Get Day Master (Day Stem)
        day_stem = day_pillar[0] # First character is Stem
        
        # Zodiac
        zodiac = lunar.getYearShengXiao()
        zodiac_en = self.get_zodiac_en(zodiac)
        zodiac_display = f"{zodiac_en} {zodiac}"
        
        # Gua
        gua_num = self.calculate_gua(lunar.getYear(), gender)
        gua_info = self.get_gua_info(gua_num)
        
        # Calculate Main Structure (命格)
        bazi = lunar.getEightChar()
        # Calculate Main Structure (命格)
        bazi = lunar.getEightChar()
        main_structure = self.calculate_main_structure(bazi)
        
        # Calculate Special Stars (神煞)
        shen_sha = self.calculate_special_stars(day_stem, year_pillar[1], day_pillar[1])
        
        # Day Master display
        day_master_info = self.get_stem_info(day_stem)
        day_master_display = f"{day_stem} ({day_master_info['en']})"

        # Hidden Stems
        hidden_stems = {
            "year": self.get_hidden_stems(year_pillar[1]),
            "month": self.get_hidden_stems(month_pillar[1]),
            "day": self.get_hidden_stems(day_pillar[1]),
            "hour": self.get_hidden_stems(hour_pillar[1])
        }

        # Five Elements Details
        five_elements_details = self.calculate_five_elements_details(lunar)

        # Luck Pillars (Da Yun)
        yun = lunar.getEightChar().getYun(1 if gender == 1 else 0)
        da_yun_arr = yun.getDaYun()
        luck_pillars = []
        for i, dy in enumerate(da_yun_arr):
            gan_zhi = dy.getGanZhi()
            gan = gan_zhi[0] if len(gan_zhi) > 0 else ""
            zhi = gan_zhi[1] if len(gan_zhi) > 1 else ""
            
            # Get elements for stem and branch
            gan_element = self.get_element_for_gan(gan) if gan else ""
            zhi_element = self.get_element_for_zhi(zhi) if zhi else ""
            
            # Determine the dominant element (we'll use the stem's element as primary)
            dominant_element = gan_element if gan_element else zhi_element
            
            # Get detailed info for bilingual display
            gan_info = self.get_stem_info(gan) if gan else {"py": "", "en": ""}
            zhi_info = self.get_branch_info(zhi) if zhi else {"py": "", "en": ""}
            
            luck_pillars.append({
                "start_age": dy.getStartAge(),
                "end_age": dy.getEndAge(),
                "gan_zhi": gan_zhi,
                "gan": gan,
                "zhi": zhi,
                "gan_en": gan_info["py"],
                "zhi_en": zhi_info["py"],
                "gan_element": gan_element,
                "zhi_element": zhi_element,
                "dominant_element": dominant_element,
                "start_year": dy.getStartYear()
            })

        # Get Ten Gods info
        ten_gods_info = self.calculate_ten_gods(lunar)
        
        # Calculate Ten Profiles scores and get detailed info
        ten_profiles_scores = self.calculate_ten_profiles_scores(lunar, hidden_stems)

        # Create element mapping for each character
        pillars_with_elements = {
            "year": {
                "stem": year_pillar[0],
                "stem_element": self.get_element_for_gan(year_pillar[0]),
                "branch": year_pillar[1],
                "branch_element": self.get_element_for_zhi(year_pillar[1]),
                "stem_ten_god": ten_gods_info["year_stem"]
            },
            "month": {
                "stem": month_pillar[0],
                "stem_element": self.get_element_for_gan(month_pillar[0]),
                "branch": month_pillar[1],
                "branch_element": self.get_element_for_zhi(month_pillar[1]),
                "stem_ten_god": ten_gods_info["month_stem"]
            },
            "day": {
                "stem": day_pillar[0],
                "stem_element": self.get_element_for_gan(day_pillar[0]),
                "branch": day_pillar[1],
                "branch_element": self.get_element_for_zhi(day_pillar[1]),
                "stem_ten_god": ten_gods_info["day_stem"]
            },
            "hour": {
                "stem": hour_pillar[0],
                "stem_element": self.get_element_for_gan(hour_pillar[0]),
                "branch": hour_pillar[1],
                "branch_element": self.get_element_for_zhi(hour_pillar[1]),
                "stem_ten_god": ten_gods_info["hour_stem"]
            }
        }
        
        # Add bilingual info to pillars
        for pillar in pillars_with_elements.values():
            if pillar["stem"]:
                pillar["stem_en"] = self.get_stem_info(pillar["stem"])["py"]
            else:
                pillar["stem_en"] = "Unknown"
                
            if pillar["branch"]:
                pillar["branch_en"] = self.get_branch_info(pillar["branch"])["py"]
            else:
                pillar["branch_en"] = "Unknown"

        # Add element info for hidden stems
        hidden_stems_with_elements = {}
        bazi = lunar.getEightChar()
        for pillar_name in ["year", "month", "day", "hour"]:
            hidden_list = hidden_stems[pillar_name]
            hidden_stems_with_elements[pillar_name] = []
            
            # Get Ten Gods for hidden stems
            branch_ten_gods_list = []
            if pillar_name == "year":
                branch_ten_gods_list = bazi.getYearShiShenZhi()
            elif pillar_name == "month":
                branch_ten_gods_list = bazi.getMonthShiShenZhi()
            elif pillar_name == "day":
                branch_ten_gods_list = bazi.getDayShiShenZhi()
            elif pillar_name == "hour":
                branch_ten_gods_list = bazi.getTimeShiShenZhi()
            
            for idx, hidden_stem in enumerate(hidden_list):
                ten_god_zh = branch_ten_gods_list[idx] if idx < len(branch_ten_gods_list) else ""
                # Use 2-letter abbreviations
                gods_map = {
                    "正印": "DR",
                    "偏印": "IR",
                    "正官": "DO",
                    "七杀": "7K",
                    "正财": "DW",
                    "偏财": "IW",
                    "食神": "EG",
                    "伤官": "HO",
                    "比肩": "F",
                    "劫财": "RW"
                }
                ten_god_en = gods_map.get(ten_god_zh, ten_god_zh)
                
                hidden_stems_with_elements[pillar_name].append({
                    "stem": hidden_stem,
                    "element": self.get_element_for_gan(hidden_stem),
                    "ten_god": f"{ten_god_en} {ten_god_zh}" if ten_god_zh else "",
                    "stem_en": self.get_stem_info(hidden_stem)["py"]
                })

        # Basic Analysis Structure
        result = {
            "solar_date": f"{year}-{month}-{day} {hour}:{minute}",
            "lunar_date": lunar.toString(),
            "gender": "Male (男)" if gender == 1 else "Female (女)",
            "gender": "Male (男)" if gender == 1 else "Female (女)",
            "zodiac": zodiac_display,
            "day_master": day_master_display,
            "life_star": gua_info,
            "main_structure": "食神 Eating God", # Mock/Placeholder for now
            "special_stars": shen_sha,
            "four_pillars": {
                "year": year_pillar,
                "month": month_pillar,
                "day": day_pillar,
                "hour": hour_pillar
            },
            "pillars_with_elements": pillars_with_elements,
            "hidden_stems": hidden_stems,
            "hidden_stems_with_elements": hidden_stems_with_elements,
            "luck_pillars": luck_pillars,
            "five_elements": self.calculate_five_elements_strength(lunar),
            "five_elements_details": five_elements_details,
            "ten_gods": ten_gods_info,
            "ten_profiles_scores": ten_profiles_scores
        }
        
        return result

    def calculate_ten_profiles_scores(self, lunar, hidden_stems):
        """Calculate scores for each Ten Profile based on presence in chart"""
        bazi = lunar.getEightChar()
        
        # Get all Ten Gods from stems and branches
        all_ten_gods = []
        
        # Stems
        all_ten_gods.append(bazi.getYearShiShenGan())
        all_ten_gods.append(bazi.getMonthShiShenGan())
        all_ten_gods.append(bazi.getTimeShiShenGan())
        
        # Branches (hidden stems)
        for branch_gods in [
            bazi.getYearShiShenZhi(),
            bazi.getMonthShiShenZhi(),
            bazi.getDayShiShenZhi(),
            bazi.getTimeShiShenZhi()
        ]:
            all_ten_gods.extend(branch_gods)
        
        # Count occurrences
        from collections import Counter
        god_counts = Counter(all_ten_gods)
        
        # Define Ten Profiles with descriptions (using 2-letter abbreviations)
        profiles_info = {
            "正印": {
                "en": "DR",
                "zh": "正印",
                "description": "Traditional learning, structured knowledge, mentorship."
            },
            "偏印": {
                "en": "IR",
                "zh": "偏印",
                "description": "Unconventional learning, intuition, self-study."
            },
            "食神": {
                "en": "EG",
                "zh": "食神",
                "description": "Creativity, talent, idea expression."
            },
            "伤官": {
                "en": "HO",
                "zh": "伤官",
                "description": "Innovation, critical thinking, breaking conventions."
            },
            "正财": {
                "en": "DW",
                "zh": "正财",
                "description": "Practical skills, steady effort, material success."
            },
            "偏财": {
                "en": "IW",
                "zh": "偏财",
                "description": "Entrepreneurial spirit, opportunity recognition."
            },
            "正官": {
                "en": "DO",
                "zh": "正官",
                "description": "Discipline, responsibility, following rules."
            },
            "七杀": {
                "en": "7K",
                "zh": "七杀",
                "description": "Competitive drive, determination, overcoming challenges."
            },
            "比肩": {
                "en": "F",
                "zh": "比肩",
                "description": "Independence, self-reliance, peer collaboration."
            },
            "劫财": {
                "en": "RW",
                "zh": "劫财",
                "description": "Assertiveness, competitiveness, taking initiative."
            }
        }
        
        # Build result - include ALL profiles, even with zero scores
        scores = []
        for god_zh, info in profiles_info.items():
            count = god_counts.get(god_zh, 0)
            # Include all profiles, even with zero scores
            scores.append({
                "name_en": info["en"],
                "name_zh": info["zh"],
                "full_name": f"{info['en']} {info['zh']}",
                "score": count,
                "description": info["description"]
            })
        
        # Sort by score descending (profiles with same score maintain order)
        scores.sort(key=lambda x: x["score"], reverse=True)
        
        return scores

    def calculate_five_elements_details(self, lunar):
        counts = self.calculate_five_elements_strength(lunar)
        total = sum(counts.values())
        
        details = []
        factors = {
            "Wood": "Represents growth, creativity, and expansion.",
            "Fire": "Symbolizes passion, energy, and transformation.",
            "Earth": "Stands for stability, support, and balance.",
            "Metal": "Represents strength, discipline, and structure.",
            "Water": "Symbolizes wisdom, adaptability, and flow."
        }
        
        for el, count in counts.items():
            percentage = (count / total * 100) if total > 0 else 0
            details.append({
                "element": el,
                "score": count, # Using count as score for now, can be weighted
                "percentage": f"{percentage:.1f}%",
                "factor": factors.get(el, "")
            })
            
        return details

    def calculate_five_elements_strength(self, lunar):
        bazi = lunar.getEightChar()
        
        # Define Maps
        gan_map = {
            "甲": "Wood", "乙": "Wood",
            "丙": "Fire", "丁": "Fire",
            "戊": "Earth", "己": "Earth",
            "庚": "Metal", "辛": "Metal",
            "壬": "Water", "癸": "Water"
        }
        
        zhi_map = {
            "寅": "Wood", "卯": "Wood",
            "巳": "Fire", "午": "Fire",
            "辰": "Earth", "戌": "Earth", "丑": "Earth", "未": "Earth",
            "申": "Metal", "酉": "Metal",
            "亥": "Water", "子": "Water"
        }
        
        counts = {"Wood": 0, "Fire": 0, "Earth": 0, "Metal": 0, "Water": 0}
        
        # Stems
        stems = [
            bazi.getYearGan(), bazi.getMonthGan(), 
            bazi.getDayGan(), bazi.getTimeGan()
        ]
        
        # Branches
        branches = [
            bazi.getYearZhi(), bazi.getMonthZhi(), 
            bazi.getDayZhi(), bazi.getTimeZhi()
        ]
        
        for s in stems:
            if s in gan_map:
                counts[gan_map[s]] += 1
                
        for b in branches:
            if b in zhi_map:
                counts[zhi_map[b]] += 1
                
        # Normalize to percentage or just raw counts? 
        # Radar chart looks better with some scale. 
        # Max possible is 8. Let's multiply by 12.5 to get percentage-ish or just return raw.
        # Returning raw counts is fine, Chart.js handles it.
        # But to make it look "fuller", maybe scale it.
        # Let's just return counts for now.
        
        return counts

    def calculate_ten_gods(self, lunar):
        bazi = lunar.getEightChar()
        
        # Mapping Chinese to English
        gods_map = {
            "正印": "Direct Resource (DR)",
            "偏印": "Indirect Resource (IR)",
            "正官": "Direct Officer (DO)",
            "七杀": "Seven Killings (7K)",
            "正财": "Direct Wealth (DW)",
            "偏财": "Indirect Wealth (IW)",
            "食神": "Eating God (EG)",
            "伤官": "Hurting Officer (HO)",
            "比肩": "Friend (F)",
            "劫财": "Rob Wealth (RW)"
        }
        
        def translate(god_zh):
            return gods_map.get(god_zh, god_zh)

        # Get Stems
        year_stem = bazi.getYearShiShenGan()
        month_stem = bazi.getMonthShiShenGan()
        hour_stem = bazi.getTimeShiShenGan()
        
        # Get Branches (Main Qi - first item)
        year_branch_list = bazi.getYearShiShenZhi()
        year_branch = year_branch_list[0] if year_branch_list else ""
        
        month_branch_list = bazi.getMonthShiShenZhi()
        month_branch = month_branch_list[0] if month_branch_list else ""
        
        day_branch_list = bazi.getDayShiShenZhi()
        day_branch = day_branch_list[0] if day_branch_list else ""
        
        hour_branch_list = bazi.getTimeShiShenZhi()
        hour_branch = hour_branch_list[0] if hour_branch_list else ""

        return {
            "year_stem": f"{translate(year_stem)} {year_stem}",
            "year_branch": f"{translate(year_branch)} {year_branch}",
            "month_stem": f"{translate(month_stem)} {month_stem}",
            "month_branch": f"{translate(month_branch)} {month_branch}",
            "day_stem": "Day Master 日主",
            "day_branch": f"{translate(day_branch)} {day_branch}",
            "hour_stem": f"{translate(hour_stem)} {hour_stem}",
            "hour_branch": f"{translate(hour_branch)} {hour_branch}"
        }
