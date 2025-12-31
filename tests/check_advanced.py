from lunar_python import Solar, Lunar

solar = Solar.fromYmdHms(1990, 2, 11, 12, 0, 0)
lunar = solar.getLunar()
bazi = lunar.getEightChar()

print("Zodiac:", lunar.getYearShengXiao())
# Gua is likely calculated from Year and Gender.
# We can implement a helper for that.

# Shen Sha
try:
    print("ShenSha Year:", bazi.getYearShenSha())
except:
    print("No getYearShenSha")

try:
    print("ShenSha Day:", bazi.getDayShenSha())
except:
    print("No getDayShenSha")

# Hidden Stems
# We can get hidden stems from Zhi
from lunar_python import Zhi
# Get the Zhi object for the day branch
day_zhi_str = bazi.getDayZhi()
day_zhi = Zhi.fromName(day_zhi_str)
print("Hidden Stems (Day):", [gan.getName() for gan in day_zhi.getHiddenGan()])

# Main Structure (NaYin or Pattern?)
# The user image says "Eating God", which implies Ten Gods structure.
# Usually determined by the Month Branch's main qi or dominant hidden stem.
