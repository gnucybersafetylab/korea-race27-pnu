"""Website content from the supplied rules and draft schedule."""
from html import escape
from pathlib import Path
import re

RULES = 'downloads/2027-roboracer-rules.hwp'
SCHEDULE = 'downloads/2027-roboracer-schedule-draft.hwp'
DAYS = [
    ('2027-01-17', '1월 17일(일)', 'January 17 (Sun)', [
        ('13:00–14:00', '등록', '등록', 'Registration', 'Team check-in'),
        ('14:00–14:30', '개회', '개회사 및 축사', 'Opening', 'Opening and congratulatory remarks'),
        ('14:30–15:00', '오리엔테이션', '대회운영 및 가이드라인', 'Orientation', 'Event operations and guidelines'),
        ('15:00–17:00', '맵핑', '팀별 맵핑·검사·그룹선택. 선착순 HW/SW 검사 후 통과팀이 연습그룹 자율선택(그룹당 8팀). 그룹 내 동시 맵핑, 알고리즘 테스트 금지.', 'Mapping', 'Mapping, inspection and group selection. First-come HW/SW inspection; passing teams choose a practice group (8 teams per group). Simultaneous group mapping; no algorithm testing.'),
        ('17:00–20:00', '그룹연습(1)', 'Group 1 → Group 2 → Group 3 → Group 4. 팀당 차량 1대만 허용.', 'Group practice (1)', 'Group 1 → Group 2 → Group 3 → Group 4. One vehicle per team on the track.'),
    ]),
    ('2027-01-18', '1월 18일(월)', 'January 18 (Mon)', [
        ('08:00–12:30', '그룹연습(2)', 'Group 1 → Group 2 → Group 3 → Group 4', 'Group practice (2)', 'Group 1 → Group 2 → Group 3 → Group 4'),
        ('12:30–13:00', '휴식', '경기 준비', 'Break', 'Race preparation'),
        ('13:00–13:10', '단체사진 촬영', '단체사진 촬영', 'Group photo', 'Group photo session'),
        ('13:10–18:10', '예선전', '팀당 4분 이내(총 참가팀 수에 따라 변경 가능). Q1~Q3 진행, 상세내용은 대회규정 참조.', 'Qualifying', 'Up to 4 minutes per team, subject to team count. Q1–Q3; see rules for details.'),
        ('18:10–18:30', '휴식', '휴식', 'Break', 'Break'),
        ('18:30–20:00', '그룹연습(3)', 'Pot 1 → Pot 2 → Pot 3 → Pot 4', 'Group practice (3)', 'Pot 1 → Pot 2 → Pot 3 → Pot 4'),
    ]),
    ('2027-01-19', '1월 19일(화)', 'January 19 (Tue)', [
        ('10:00–20:00', '1:1 대결 · 조별리그', 'Head-to-head (Group Stage). Day 4 진출자 그룹당 3팀씩 선발.', 'Head-to-head · Group stage', 'Three teams per group advance to Day 4.'),
    ]),
    ('2027-01-20', '1월 20일(수)', 'January 20 (Wed)', [
        ('10:00–16:00', '1:1 대결 · 토너먼트', 'Head-to-head (Tournament). 규정 6.1절: 32강, 참가팀 수에 따라 경기 구성 변경 가능.', 'Head-to-head · Tournament', 'Rule 6.1 specifies a round of 32; format may change depending on team count.'),
        ('16:00–17:20', '수상팀 발표', '수상팀(1–8위) 발표, 팀당 10분 이내.', 'Award-winning team presentations', 'Presentations by teams ranked 1–8; up to 10 minutes per team.'),
        ('17:20–17:30', '휴식', '시상식 준비', 'Break', 'Awards ceremony preparation'),
        ('17:30–17:50', '폐회 및 시상', '폐회식 및 시상식', 'Closing and awards', 'Closing and awards ceremony'),
    ]),
]


def table(headers, rows, caption):
    return '<div class="table-scroll"><table><caption>' + escape(caption) + '</caption><thead><tr>' + ''.join('<th scope="col">'+escape(x)+'</th>' for x in headers) + '</tr></thead><tbody>' + ''.join('<tr>'+''.join('<td>'+escape(x)+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'


def technical_notice(ko):
    title = '기술자료 제출 · 2027년 1월 17일까지' if ko else 'Technical material due January 17, 2027'
    text = '차량의 소프트웨어·하드웨어 기술 요약을 이메일로 제출하세요. 지정 형식은 없습니다. 참가신청 마감(1월 8일 17:00)과 별도이며, 기술자료 마감 시각은 원문에 명시되어 있지 않습니다.' if ko else 'Email a summary of your vehicle’s software and hardware. No fixed format is required. This is separate from the January 8, 17:00 application deadline. The source specifies no submission time for technical material.'
    return f'<div class="notice"><h2>{title}</h2><p>{text} <a href="mailto:igot0824@pusan.ac.kr">igot0824@pusan.ac.kr</a></p></div>'


def detailed_schedule(c):
    ko = c.lang == 'ko'
    title = '세부일정(안)' if ko else 'Detailed timetable (draft)'
    note = '모든 시간은 한국시간(KST)입니다. 세부일정은 대회 운영에 따라 변경될 수 있습니다.' if ko else 'All times are KST (UTC+9). This draft timetable may change with event operations.'
    link = '세부일정(안) 원본 다운로드 (HWP)' if ko else 'Download original draft timetable (Korean HWP)'
    out = f'<section id="detailed-schedule"><div class="section-head"><p class="eyebrow">DAILY PROGRAM · DRAFT</p><h2>{title}</h2><p>{note}</p><a class="text-link" href="{c.asset(SCHEDULE)}" download>{link}</a></div>{technical_notice(ko)}</section>'
    for i, (date, kr, en, rows) in enumerate(DAYS, 1):
        label = f'Day {i} · {kr if ko else en}'
        out += f'<section><div class="section-head"><h2><time datetime="{date}">{label}</time></h2></div>'
        out += table(['시간 (KST)', '프로그램', '세부사항'] if ko else ['Time (KST)', 'Program', 'Details'], [(r[0], r[1] if ko else r[3], r[2] if ko else r[4]) for r in rows], label) + '</section>'
    return out


def full_rules(c):
    text = (Path(__file__).resolve().parent.parent / 'docs/2026-12-31-event-update/rules-source.txt').read_text()
    lines = [x.strip() for x in text.splitlines() if x.strip()]
    out = '<section id="full-rules" lang="ko"><div class="section-head"><h2>2027 규정 전문 (한국어)</h2><p>수정일자: 2026-12-28. 원문의 문구와 수치를 유지했습니다. 서식·도해는 HWP 원본도 함께 확인하세요.</p></div><div class="rules-copy">'
    i = 0
    while i < len(lines):
        line = lines[i]
        if line == '순위':
            headers = lines[i:i+5]
            cells = lines[i+5:i+65]
            out += table(headers, [cells[j:j+5] for j in range(0, 60, 5)], '5.8.1 예선 경기 예시')
            i += 65
            continue
        if line == '위반 사항':
            headers = lines[i:i+3]
            cells = lines[i+3:i+36]
            out += table(headers, [cells[j:j+3] for j in range(0, 33, 3)], '9. 페널티')
            i += 36
            continue
        tag = 'h3' if re.match(r'^\d+\. ', line) else 'h4' if re.match(r'^\d+\.\d+', line) or line.startswith('Case ') else 'p'
        out += f'<{tag}>{escape(line)}</{tag}>'
        if line.startswith('트랙 레이아웃'):
            out += f'<figure><img src="{c.asset("assets/2027-track-layout.jpg")}" alt="규정 원문의 트랙 레이아웃 참고도" loading="lazy"><figcaption>규정 원문 도해 · 실제 레이아웃은 달라질 수 있습니다.</figcaption></figure>'
        i += 1
    return out + '</div></section>'


def official_materials(c):
    ko = c.lang == 'ko'
    heading = '2027 경기·차량 규정' if ko else '2027 race and vehicle rules'
    note = '2026년 12월 28일 개정본입니다. 아래 전문과 원본을 확인하세요.' if ko else 'Revised December 28, 2026. See the English summary below and the full Korean rules. The Korean HWP is the original source.'
    download = '규정 원본 다운로드 (HWP)' if ko else 'Download original rules (Korean HWP)'
    read = '규정 전문 읽기 ↓' if ko else 'Read full rules in Korean ↓'
    timetable = '세부 시간표(안)' if ko else 'Detailed timetable (draft)'
    out = f'<section><div class="section-head"><p class="eyebrow">OFFICIAL 2027 · REVISED 2026-12-28</p><h2>{heading}</h2><p>{note}</p></div><div class="card-grid cols-2"><article class="card resource-card"><span class="chip ok">2026-12-28</span><h3>{heading}</h3><a class="text-link" href="{c.asset(RULES)}" download>{download}</a><p><a href="#full-rules">{read}</a></p></article><article class="card resource-card"><span class="chip neutral">DRAFT</span><h3>{timetable}</h3><a class="text-link" href="{c.to("timeline")}">{timetable} →</a><p><a href="{c.asset(SCHEDULE)}" download>HWP ↓</a></p></article></div></section><section>{technical_notice(ko)}</section>'
    if ko:
        bullets = [
            ('차량·트랙', '폭 238~341mm, 길이 454~654mm. 연산장치 1개·라이다 1개·구동 모터 1개, 배터리 총 4S 이하. 트랙 약 8×22m, 최소 폭 1m. BEXCO 제2전시장 3층 Hall 5A의 우레탄 코팅 콘크리트 바닥으로 미끄러움에 유의하세요.'),
            ('검사·안전', '첫날 연습 전 검사, 하드웨어 변경 시 재검사. 토글 방식 킬 스위치 필수. 2대 이상 주행 시 감지 박스와 폼 범퍼 필수. 감지 박스는 높이 10~30cm의 모든 수평면에서 최소 12×12cm, 4면이 막혀 있어야 합니다.'),
            ('예선', '전체 4분 이내(참가팀 수에 따라 변경 가능). Q1: 장애물 없이 3바퀴, Q2: 무작위 장애물 2개를 피해 3바퀴, Q3: 장애물 없이 1분간 최단 랩타임. 순차 진행하며 단계 사이 버퍼 랩 1바퀴씩 있습니다. Fully Autonomous 달성 여부가 순위의 첫 기준입니다.'),
            ('본선', '1월 19일 조별리그에서 그룹당 3팀 선발, 20일 32강 토너먼트(참가팀 수에 따라 변경 가능). 10랩 선착순, 8강 이후 20랩으로 변경 가능. 정적 장애물 3개는 선두가 절반을 완주하면 제거합니다.'),
            ('주행·페널티', '모든 연산은 차량 내부에서 수행하며 정상 주행 중 데이터 전송과 수동 개입은 금지됩니다. 비상정지 예외는 원문을 확인하세요. 본선 경고 2회는 1랩 페널티, 페널티 3랩 누적 시 실격입니다.'),
        ]
    else:
        bullets = [
            ('Vehicle and track', 'Width 238–341 mm; length 454–654 mm. One computing unit, one LiDAR, one drivetrain motor; total battery cells at most 4S. Approx. 8×22 m track, minimum width 1 m, on smooth urethane-coated concrete at BEXCO Exhibition Center II, 3F, Hall 5A.'),
            ('Inspection and safety', 'Pass inspection before practice on Day 1; hardware changes require reinspection. A toggle kill switch is required. A detection box and foam bumper are required when multiple cars share the track. The box must occupy at least 12×12 cm on every horizontal plane 10–30 cm above ground, with all four sides closed.'),
            ('Qualifying', 'Up to 4 minutes overall, subject to team count. Q1: 3 obstacle-free laps. Q2: 3 laps avoiding 2 random obstacles. Q3: fastest lap within 1 minute, without obstacles. Complete stages in order, with a buffer lap between stages. Fully Autonomous status takes priority in ranking; see section 5.5 for full conditions.'),
            ('Head-to-head', 'Jan 19 group stage: 3 teams per group advance. Jan 20: round-of-32 tournament, subject to team count. First to 10 laps; races from the quarterfinals onward may change to 20 laps. Three obstacles are removed when the leader completes half the target laps.'),
            ('Control and penalties', 'All computation must run onboard. No data transmission to the car or manual intervention during normal driving; see the original for emergency exceptions. In head-to-head racing, 2 warnings incur a 1-lap penalty; 3 accumulated penalty laps lead to disqualification.'),
        ]
    title = '핵심 규정 안내' if ko else 'Key rules · English summary'
    note = '아래는 요약입니다. 세부 조건과 예외는 전문 및 원본을 확인하세요.' if ko else 'This summary does not replace the Korean source. Consult the full rules for conditions and exceptions.'
    out += f'<section><div class="section-head"><h2>{title}</h2><p>{note}</p></div><ol class="steps">'
    out += ''.join(f'<li><h3>{escape(h)}</h3><p>{escape(t)}</p></li>' for h, t in bullets) + '</ol></section>'
    return out + full_rules(c)
