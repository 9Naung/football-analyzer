"""
Football Match Analyzer - Main Program
วิเคราะห์ผลฟุตบอลและทำนายผลแข่งขัน
"""

import csv
from typing import Dict, List, Tuple
from analyzer import FootballAnalyzer


def load_data(filepath: str) -> List[Dict]:
    """โหลดข้อมูลจากไฟล์ CSV"""
    matches = []
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            matches = list(reader)
        print(f"✅ โหลดข้อมูล {len(matches)} นัดแข่งสำเร็จ")
        return matches
    except FileNotFoundError:
        print(f"❌ ไม่พบไฟล์: {filepath}")
        print("📝 ดาวน์โหลดข้อมูล CSV จาก:")
        print("   https://github.com/xgabora/Club-Football-Match-Data-2000-2025")
        return []
    except Exception as e:
        print(f"❌ ข้อผิดพลาด: {e}")
        return []


def display_analysis(team1: str, team2: str, analyzer: FootballAnalyzer):
    """แสดงผลวิเคราะห์"""
    print(f"\n{'='*70}")
    print(f"📊 วิเคราะห์: {team1} vs {team2}")
    print(f"{'='*70}\n")
    
    # หาการแข่งคล้ายกัน
    similar = analyzer.find_similar_matches(team1, team2, limit=5)
    
    if similar:
        print(f"🔍 พบการแข่งคล้ายกัน {len(similar)} นัด:\n")
        for i, match in enumerate(similar, 1):
            date = match.get('Date', 'N/A')
            home = match.get('HomeTeam', 'N/A')
            away = match.get('AwayTeam', 'N/A')
            fthg = match.get('FTHG', '0')
            ftag = match.get('FTAG', '0')
            print(f"  {i}. {date:12} | {home:20} {fthg}-{ftag} {away}")
    else:
        print("⚠️  ไม่พบการแข่งคล้ายกัน - ใช้สูตรเบื้องต้น\n")
    
    # คำนวณโอกาสชนะ
    p_team1, p_draw, p_team2 = analyzer.calculate_win_probability(team1, team2)
    
    print(f"\n📈 ความน่าจะเป็น:")
    print(f"  🟢 {team1:25} ชนะ: {p_team1*100:6.1f}%")
    print(f"  🟡 {'เสมอ':25}:      {p_draw*100:6.1f}%")
    print(f"  🔴 {team2:25} ชนะ: {p_team2*100:6.1f}%")
    
    # ทำนายผล
    probabilities = {'home': p_team1, 'draw': p_draw, 'away': p_team2}
    prediction = max(probabilities, key=probabilities.get)
    
    if prediction == 'home':
        pred_text = f"🟢 {team1} น่าจะชนะ"
        max_prob = p_team1
    elif prediction == 'draw':
        pred_text = "🟡 น่าจะเสมอ"
        max_prob = p_draw
    else:
        pred_text = f"🔴 {team2} น่าจะชนะ"
        max_prob = p_team2
    
    print(f"\n🎯 ทำนายผล: {pred_text} (ความมั่นใจ: {max_prob*100:.1f}%)")
    print(f"{'='*70}\n")


def main():
    """โปรแกรมหลัก"""
    print("\n" + "="*70)
    print("⚽  FOOTBALL MATCH ANALYZER")
    print("="*70)
    
    # โหลดข้อมูล
    print("\n📂 โหลดข้อมูล...")
    matches = load_data('data/matches.csv')
    
    if not matches:
        print("\n📝 ขั้นตอนต่อไป:")
        print("1. ดาวน์โหลดไฟล์ CSV จาก:")
        print("   https://github.com/xgabora/Club-Football-Match-Data-2000-2025")
        print("2. วางไฟล์ในโฟลเดอร์ data/ ชื่อ matches.csv")
        print("3. รัน python main.py อีกครั้ง")
        return
    
    # สร้าง analyzer
    analyzer = FootballAnalyzer(matches)
    
    # ตัวอย่างการวิเคราะห์
    print("\n📊 ตัวอย่างการวิเคราะห์:\n")
    
    # ลองค้นหาทีมที่มีข้อมูล
    teams = analyzer.get_all_teams()[:5]
    
    if len(teams) >= 2:
        team1, team2 = teams[0], teams[1]
        display_analysis(team1, team2, analyzer)
    
    # เ��นูเชิงโต้ตอบ
    while True:
        print("\n" + "="*70)
        print("🎯 เมนู:")
        print("1. วิเคราะห์การแข่งระหว่างสองทีม")
        print("2. ดูสถิติทีม")
        print("3. ออก")
        print("="*70)
        
        choice = input("\nเลือก (1-3): ").strip()
        
        if choice == '1':
            team1 = input("ป้อนชื่อทีมที่ 1: ").strip()
            team2 = input("ป้อนชื่อทีมที่ 2: ").strip()
            if team1 and team2:
                display_analysis(team1, team2, analyzer)
            else:
                print("❌ ชื่อทีมไม่ถูกต้อง")
        
        elif choice == '2':
            team = input("ป้อนชื่อทีม: ").strip()
            if team:
                stats = analyzer.get_team_stats(team)
                if stats:
                    print(f"\n📊 สถิติของ {team}:")
                    print(f"  ชนะ: {stats['wins']}")
                    print(f"  แพ้: {stats['losses']}")
                    print(f"  เสมอ: {stats['draws']}")
                    print(f"  รวม: {stats['wins'] + stats['losses'] + stats['draws']}")
                else:
                    print("❌ ไม่พบข้อมูลทีม")
        
        elif choice == '3':
            print("\n👋 ยา! ขอบคุณที่ใช้ Football Analyzer")
            break
        
        else:
            print("❌ ตัวเลือกไม่ถูกต้อง")


if __name__ == '__main__':
    main()