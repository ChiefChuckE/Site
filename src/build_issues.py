# Builds chiefchucke.com/issues/ pages from the ISSUES list below.
# To add an issue or an update: edit the data, run `python3 src/build_issues.py`, commit, push to main.
import html, os, json
ROOT = os.path.join(os.path.dirname(__file__), '..', 'issues')
E = html.escape

ISSUES = [
 dict(
  slug='wildland-smoke',
  kicker='Healthy Lungs for Heroes Act · S. 5930 · S. 5931',
  title='Smoke Now. Better Masks Later.',
  status='One law signed. Two bills waiting.', status_note='The smoke law was signed Dec. 23, 2026. Two Senate bills must pass before this Congress ends on Jan. 3, 2027, or they start over.',
  short=('At a building fire, you wear an air pack. On a wildfire, hand crews work in the smoke. A new law orders a plan for better masks and a smoke limit. '
         'No mask is fully certified for wildfire yet.'),
  why=('Lungs, injuries, families. All good, all needed. But none of the three adds a check on the firefighter\'s mind before something breaks. That is my opinion.'),
  facts=[
   ('The law', 'Healthy Lungs for Heroes Act. Signed Dec. 23, 2026, as part of the 2026 Farm Bill. Led by Sen. Adam Schiff (D-CA) and Sen. John Curtis (R-UT).'),
   ('The mask plan', 'The Forest Service, working with Interior, has one year to write a plan to make the gear available. That puts it at Dec. 23, 2027.'),
   ('The smoke limit', 'The law also orders a smoke exposure standard. I found no deadline for that part.'),
   ('Masks right now', 'Since June 24, 2026, federal crews can wear an N95 for lighter work like mop-up, after training. N95s do not stop carbon monoxide.'),
   ('Bill 1: S. 5930', 'Injury insurance for federal wildland firefighters. Pays $25,000 to $100,000. The government pays half the cost. Sen. Tim Sheehy (R-MT) and Sen. Alex Padilla (D-CA).'),
   ('Bill 2: S. 5931', 'A fund for families. Up to $10,000 when a federal wildland firefighter is killed on duty, plus travel help up to $10,000 if they are killed or badly hurt. Same two senators.'),
   ('Who is left out', 'State, county and contract crews are not in the two bills. The smoke law does cover federal contract crews.'),
  ],
  quotes=[],
  timeline=[
   ('June 24, 2026', 'Federal crews get the OK for N95s on the fire line for lighter work, after training.'),
   ('Dec. 11, 2026', 'S. 5930 and S. 5931 are introduced in the Senate.'),
   ('Dec. 23, 2026', 'The Healthy Lungs for Heroes Act is signed into law.'),
   ('Jan. 3, 2027', 'This Congress ends. Bills that did not pass start over.'),
   ('Dec. 23, 2027', 'The mask plan is due.'),
  ],
  actions=[
   ('Work on a hand crew?', 'Tell Chuck how many days straight you have worked in the smoke. <a href="mailto:Chief@MyUnNormalLife.com?subject=Wildland%20smoke">Email Chuck</a>'),
   ('Share it', 'Send this page to somebody on a hand crew.'),
  ],
  videos=[('RdSmxeBSyco', 'Smoke Now. Better Masks Later.', 'Dec. 30, 2026')],
  receipts=[
   ('Senate passes Curtis bill on respiratory protection', 'Sen. John Curtis', 'Dec. 18, 2026', 'https://www.curtis.senate.gov/newsroom/press-releases/senate-passes-curtis-bill-to-mandate-respiratory-protection-requirements-for-federal-firefighters/'),
   ('House sponsors on the bill signed into law', 'Rep. George Whitesides', 'Dec. 24, 2026', 'https://whitesides.house.gov/2026/12/24/reps-whitesides-fong-min-secure-first-ever-respiratory-protections-for-federal-wildland-firefighters-celebrate-bipartisan-bill-signed-into-law/'),
   ('What the new law says, and what it leaves out', 'The Hotshot Wake Up', 'Dec. 24, 2026', 'https://thehotshotwakeup.substack.com/p/new-law-creates-wildfire-smoke-task'),
   ('N95 respirators: where they can and cannot be used', 'National Interagency Fire Center', '2026', 'https://health.nifc.gov/node/9'),
   ('S. 5930, Wildland Firefighter Insurance Modernization Act of 2026', 'GovInfo', 'Dec. 11, 2026', 'https://www.govinfo.gov/app/details/BILLS-119s5930is'),
   ('S. 5931, Wildland Firefighter Family Benefits Fund Act', 'GovInfo', 'Dec. 11, 2026', 'https://www.govinfo.gov/app/details/BILLS-119s5931is'),
  ],
  coverage=[], coverage_note='',
  updates=[('Dec. 30, 2026', 'Issue page opened with the Chief\'s Pulse Report episode.')],
 ),
 dict(
  slug='safe-harbor',
  kicker='Federal · Letter from 7 senators',
  title='The Safe Harbor Letter',
  status='Waiting on answers', status_note='Departments must answer by Jan. 29, 2027',
  short=('On Dec. 11, 2026, seven U.S. senators from both parties asked five federal departments for "safe harbor" rules. '
         'Safe harbor means a first responder can ask for mental health help without losing their job, their pay or their promotion.'),
  why=('It\'s a good letter. But it starts after someone raises their hand. Prevention means nobody has to. '
       'A paid, confidential check-in once a year, for everyone, makes it just part of the job, like a physical.'),
  facts=[
   ('Who signed', 'Sen. John Fetterman (led it), with Sens. Lankford, Grassley, Tillis, Gallego, Kim and Slotkin. 4 Democrats, 3 Republicans.'),
   ('Sent to', 'Defense, Justice, Interior, Agriculture and Homeland Security.'),
   ('Covers', 'Federal responders only: federal firefighters (including wildland crews), federal police, corrections officers and border agents. The letter also names EMTs, paramedics, and 911 and 988 operators. It does not cover city or county departments.'),
   ('What it is', 'A letter, not a law. No senator from California signed it.'),
   ('Deadline', 'Written answers due Jan. 29, 2027.'),
  ],
  quotes=[
   ('"They should not face stigma or threats to their jobs for seeking treatment."', 'Letter from Sen. Fetterman et al., Dec. 11, 2026'),
   ('Fitness-for-duty exams "should not be used to punish employees who seek help."', 'Letter from Sen. Fetterman et al., Dec. 11, 2026'),
  ],
  timeline=[
   ('2023', 'Customs and Border Protection makes its own safe harbor rules. The letter points to it as a model.'),
   ('Dec. 11, 2026', 'Seven senators send the letter to five departments.'),
   ('Dec. 16, 2026', 'Chief\'s Pulse Report breaks it down (video below).'),
   ('Jan. 29, 2027', 'Departments\' written answers due. We\'ll post them here.'),
  ],
  actions=[
   ('Share the video', 'Most first responders never heard about this letter. Send it to one person on your crew.'),
   ('Want prevention, not just protection?', 'Sign Check the Firefighter: a paid, confidential check-in once a year. <a href="/check/">Sign in 10 seconds</a>.'),
  ],
  videos=[('4fJKVoD298E','7 Senators Signed a Letter About First Responder Mental Health. You Never Heard About It.','Dec. 16, 2026')],
  receipts=[
   ('The letter (PDF)', 'U.S. Senate, Office of Sen. Fetterman', 'Dec. 11, 2026', 'https://www.fetterman.senate.gov/wp-content/uploads/2026/12/2026-12-11-Ltr-re-First-Responder-Mental-Health-FINAL.pdf'),
   ('Fetterman press release', 'fetterman.senate.gov', 'Dec. 2026', 'https://www.fetterman.senate.gov/fetterman-colleagues-urge-agencies-to-protect-mental-health-and-jobs-of-first-responders/'),
   ('Gallego press release', 'gallego.senate.gov', 'Dec. 2026', 'https://www.gallego.senate.gov/news/press-releases/gallego-colleagues-demand-the-administration-better-protect-mental-health-and-jobs-of-first-responders/'),
  ],
  coverage=[
   ('Tampa Free Press', 'Dec. 14, 2026', 'https://www.tampafp.com/pennsylvania-sen-fetterman-teams-up-with-gop-to-protect-first-responders-who-seek-mental-health-care/'),
   ('Cactus Politics', 'Dec. 14, 2026', 'https://cactuspolitics.com/2026/12/ruben-gallego-demands-that-departments-improve-mental-healthcare-for-their-first-responders/'),
   ('WDAC radio', 'Dec. 15, 2026', 'https://wdac.com/senators-urge-safe-harbor-policies-to-protect-federal-first-responders/'),
   ('Hyperlocal Loop', 'Dec. 2026', 'https://hyperlocalloop.com/bipartisan-senators-push-federal-protections-for-first-responders-seeking-mental-health-care/'),
  ],
  coverage_note='Not covered (as of Dec. 16, 2026): AP, NPR, the big fire and police trade sites, and every California outlet we checked.',
  updates=[('Dec. 17, 2026', 'Issue page opened.')],
 ),
 dict(
  slug='911-dispatchers',
  kicker='Federal · S. 725, the Enhancing First Response Act',
  title='911 Dispatchers Are Still "Clerical"',
  status='Stuck in the House', status_note='Passed the Senate unanimously. No House vote.',
  short=('The federal government still counts 911 dispatchers as "Office and Administrative Support," the same group as secretaries. '
         'S. 725 would count them as protective service workers. The Senate passed it unanimously on Sept. 10, 2025. The House has never voted on it.'),
  why=('Dispatchers hear the worst moment of a stranger\'s life, then take the next call. Studies find probable PTSD in 17.6% to 24.6% of dispatchers, '
       'compared with 6.4% of firefighters. If the House does not vote before this Congress ends, the bill dies and dispatchers start over.'),
  facts=[
   ('The bill', 'S. 725, the Enhancing First Response Act (Senate: Klobuchar and Blackburn). House version: H.R. 637, the 911 SAVES Act (Torres).'),
   ('Senate', 'Passed by unanimous consent, Sept. 10, 2025.'),
   ('House', 'Received Sept. 11, 2025 and held at the desk. No vote since.'),
   ('Champions', 'Reps. Norma Torres (D-CA) and Kat Cammack (R-FL), co-chairs of the NextGen 9-1-1 Caucus.'),
   ('Deadline', 'The 119th Congress ends Jan. 3, 2027. The House can go home for the year before that.'),
  ],
  quotes=[],
  timeline=[
   ('2017', 'The 911 SAVES Act is first introduced. Dispatchers have been asking ever since.'),
   ('July 2019 & Sept. 2021', 'The House passes it twice as defense-bill amendments. Neither becomes law.'),
   ('Jan. 22, 2025', 'H.R. 637 introduced in the House.'),
   ('Sept. 10, 2025', 'Senate passes S. 725 unanimously.'),
   ('Sept. 11, 2025', 'S. 725 arrives in the House and sits.'),
   ('July 2, 2026', 'Reps. Cammack and Torres ask the Speaker to bring it to the floor.'),
   ('Dec. 7, 2026', 'Torres and Cammack write House leadership again, asking for a vote before this Congress ends.'),
   ('Dec. 9, 2026', 'MAYDAY Day 39, "Check the Dispatcher" (video below).'),
   ('Dec. 17, 2026', 'Chief\'s Pulse Report update (video below).'),
   ('Jan. 3, 2027', 'The 119th Congress ends. No vote means the bill dies.'),
  ],
  actions=[
   ('1. Find your Representative', 'Go to <a href="https://www.house.gov/representatives/find-your-representative">house.gov</a> and put in your ZIP code.'),
   ('2. Call', 'Capitol switchboard: <b>202-224-3121</b>. Ask for your Representative\'s office.'),
   ('3. Ask one question', '"Will you push to bring S. 725 to a vote before the House goes home for the year?"'),
   ('4. Write down the answer', 'Then post it in the comments on the video. Receipts matter.'),
  ],
  videos=[('QQWFYtzV60w','911 Dispatchers Are Still "Clerical." S. 725 Is Running Out of Time.','Dec. 17, 2026'),
          ('9dO7nykA9xk','MAYDAY Day 39: Check the Dispatcher','Dec. 9, 2026')],
  receipts=[
   ('S. 725, bill text and actions', 'Congress.gov', '119th Congress', 'https://www.congress.gov/bill/119th-congress/senate-bill/725'),
   ('H.R. 637, the 911 SAVES Act', 'Congress.gov', '119th Congress', 'https://www.congress.gov/bill/119th-congress/house-bill/637'),
   ('Cammack and Torres letter to the Speaker (PDF)', 'via APCO International', 'July 2, 2026', 'https://www.apcointl.org/~documents/docs/ng911-caucus-letter070226?layout=file'),
   ('NextGen 9-1-1 Caucus co-chairs urge House passage', 'APCO International', 'July 9, 2026', 'https://www.apcointl.org/psc/nextgen-9-1-1-caucus-co-chairs-urge-house-passage-of-enhancing-first-response-act/'),
   ('Rep. Torres press releases (Dec. 7, 2026 letter)', 'torres.house.gov', 'Dec. 7, 2026', 'https://torres.house.gov/media-center/press-releases'),
  ],
  research=[
   'Probable PTSD 17.6% to 24.6% in 911 dispatchers vs. 6.4% in firefighters (Lilly & Allen, 2015, cited in the 911.gov NG911 PTSD white paper).',
   '2024 review of 7,759 call-handlers and dispatchers in 9 countries: PTSD 17.8%, depression 28.2% (Osório et al., Occupational Medicine, 2024).',
  ],
  coverage=[],
  coverage_note='Barely covered on video. Reveal (Center for Investigative Reporting) is the strongest current coverage.',
  updates=[('Dec. 17, 2026', 'Issue page opened. Thank you to Reps. Torres and Cammack.'),
           ('Dec. 22, 2026', 'See the bigger pattern: <a href="/issues/dispatchers-left-out/">Who Keeps Leaving Dispatchers Out?</a>')],
 ),
 dict(
  slug='check-the-firefighter',
  kicker='California · Cal/OSHA petition',
  title='Check the Firefighter',
  status='Petition filed', status_note='Cal/OSHA Standards Board has 6 months to answer',
  short=('Every shift, we check the engine. Nobody checks the firefighter. We asked California for a paid, confidential mental health check-in once a year '
         'for every firefighter, the same as the annual physical. Not a fit-for-duty test. Nobody loses their job over it.'),
  why=('California already has a firefighter PTSD presumption and peer support laws. What it doesn\'t have is a rule that checks on every firefighter before they have to raise their hand.'),
  facts=[
   ('Filed', 'Nov. 28, 2026, with the Cal/OSHA Occupational Safety and Health Standards Board, by Chief Chuck E Carroll for The UnNormal Foundation.'),
   ('What happens next', 'The Board must grant or deny a petition within 6 months.'),
   ('Signatures', 'Sign at chiefchucke.com/check. No account, no money ask.'),
  ],
  quotes=[],
  timeline=[
   ('Nov. 28, 2026', 'Petition filed with the Cal/OSHA Standards Board. MAYDAY Day 28 video posted.'),
   ('Nov. 30, 2026', 'Signature page opens at chiefchucke.com/check.'),
   ('By May 2027', 'Board decision due (6 months from filing).'),
  ],
  actions=[
   ('Sign it', '<a href="/check/">chiefchucke.com/check</a>. 10 seconds.'),
   ('Share it', 'Send it to one firefighter, and one firefighter\'s family.'),
  ],
  videos=[('0-ugxi-3fI0','MAYDAY Day 28: Check the Firefighter','Nov. 28, 2026')],
  receipts=[
   ('How Cal/OSHA petitions work', 'CA Dept. of Industrial Relations', '', 'https://www.dir.ca.gov/oshsb/petitions.html'),
   ('Sign the petition', 'chiefchucke.com', '', 'https://chiefchucke.com/check/'),
   ('Change.org petition', 'Change.org', 'Nov. 28, 2026', 'https://www.change.org/p/check-the-firefighter-yearly-mental-health-checks-for-california-firefighters'),
  ],
  coverage=[], coverage_note='',
  updates=[('Dec. 17, 2026', 'Issue page opened. Waiting on the petition number from the Board.')],
 ),
 dict(
  slug='psob-benefits',
  kicker='Federal · S. 3897, PSOB Expansion Act',
  title='The Benefit That Makes Families Wait',
  status='Signed into law', status_note='The White House announced the signing Dec. 30, 2026.',
  short=('When a police officer, firefighter or EMS provider dies in the line of duty or is permanently disabled, the federal Public Safety Officers\' Benefits (PSOB) program pays a one-time benefit. '
         'Families have waited years. S. 3897, now law, puts deadlines on the program.'),
  why=('In April 2026, 656 of 1,494 pending PSOB claims had been waiting a year or more. The AP found more than 120 waiting five years or longer. '
       'Deadlines help families. But every dollar in this program is paid after the worst has already happened.'),
  facts=[
   ('The bill', 'S. 3897, the Officer John Barnes and Chief Michael Ansbro Public Safety Officers\' Benefit Program Expansion Act of 2026.'),
   ('Sponsors', 'Sens. Kirsten Gillibrand (D-NY) and Ted Cruz (R-TX). Reps. Dave Min (D-CA) and Randy Weber (R-TX).'),
   ('Votes', 'Senate: unanimous consent, August 2026. House: 392-8, Dec. 8, 2026.'),
   ('What it changes', 'Missing paperwork flagged within 90 days. A decision within 270 days of a complete claim, or an interim payment. Subpoenas when agencies don\'t send records in 30 days. Yearly audits of claims pending over a year.'),
   ('Who PSOB covers', 'Police, firefighters and EMS. Since a 2022 law, PTSD and suicide can qualify after certain events.'),
  ],
  quotes=[],
  timeline=[
   ('May 18, 2018', 'Officer John Barnes is critically wounded in the Santa Fe High School shooting in Texas.'),
   ('Aug. 16, 2022', 'The Public Safety Officer Support Act opens PSOB to PTSD and suicide after certain events.'),
   ('Sept. 27, 2024', 'GAO reports PSOB claims nearly doubled to about 900 a year.'),
   ('Apr. 19, 2026', 'PSOB report: 1,494 claims pending, 656 for a year or more.'),
   ('Aug. 2026', 'Senate passes S. 3897 by unanimous consent.'),
   ('Dec. 8, 2026', 'House passes S. 3897, 392-8.'),
   ('Dec. 18, 2026', 'S. 3897 is presented to the President. He has 10 days, Sundays not counted.'),
   ('Dec. 30, 2026', 'The White House announces S. 3897 is signed into law.'),
  ],
  actions=[
   ('Families waiting on a claim', 'The PSOB program page is <a href="https://bja.ojp.gov/program/psob">bja.ojp.gov/program/psob</a>.'),
   ('Share the story', 'Send this page to a family, a chaplain or a union rep who helps with line-of-duty claims.'),
  ],
  videos=[],
  receipts=[
   ('Congress passes bill to speed PSOB benefits', 'Officer.com', 'Dec. 2026', 'https://www.officer.com/command-hq/news/55424028/congress-passes-bill-to-speed-death-and-disability-benefits-for-public-safety-officers'),
   ('House roll call 340 (392-8)', 'Office of the Clerk, U.S. House', 'Dec. 8, 2026', 'https://clerk.house.gov/Votes/2026340'),
   ('FOP statement on passage', 'Fraternal Order of Police', 'Dec. 8, 2026', 'https://fop.net/2026/12/fop-calls-passage-of-psob-expansion-bill-a-victory-for-injured-officers-and-survivor-families/'),
   ('PSOB pending-claims report', 'Bureau of Justice Assistance', 'Apr. 19, 2026', 'https://bja.ojp.gov/program/psob/psob-data/current-psob-reports/180DayReport'),
   ('President signs S. 3897 (list of 103 bills)', 'The White House', 'Dec. 30, 2026', 'https://www.whitehouse.gov/briefings-statements/2026/12/president-trump-signed-103-congressional-bills-into-law-and-issued-3-vetoes/'),
   ('S. 3897 official bill status', 'GovInfo', 'Dec. 19, 2026', 'https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s3897.xml'),
   ('GAO-24-105549: PSOB program review', 'U.S. GAO', 'Sept. 27, 2024', 'https://www.gao.gov/products/gao-24-105549'),
  ],
  coverage=[
   ('AP: a widow still fighting a backlogged program', 'June 2025', 'https://www.yahoo.com/news/border-patrol-agent-died-2009-040314418.html'),
   ('KPRC: six years later, Officer Barnes still fighting for benefits', 'May 16, 2024', 'https://www.click2houston.com/news/investigates/2024/05/16/six-years-after-mass-shooting-wounded-santa-fe-isd-police-officer-still-fighting-for-benefits'),
  ],
  coverage_note='',
  updates=[('Dec. 17, 2026', 'Issue page opened. Waiting on the President\'s signature.'),
           ('Dec. 22, 2026', 'Correction: the official record shows the bill reached the President Dec. 18, not Dec. 17. Not signed as of the Dec. 19 official record.'),
           ('Dec. 30, 2026', 'Signed. The White House list published today shows S. 3897 is law.')],
 ),
 dict(
  slug='hero-act',
  kicker='Federal · S. 5704, the HERO Act',
  title='The HERO Act: Counting What Nobody Counts',
  status='Introduced', status_note='Senate HELP Committee',
  short=('There is no official national count of first responder suicides. The HERO Act (Helping Emergency Responders Overcome) would build one, '
         'fund peer support in fire and EMS departments, and train therapists on first responder culture.'),
  why=('You can\'t fix what you don\'t count. But this bill counts us after we\'re gone. It doesn\'t put a yearly check-in in front of every firefighter before something goes wrong.'),
  facts=[
   ('The bill', 'S. 5704, Helping Emergency Responders Overcome (HERO) Act. Announced by Sen. Jacky Rosen (D-NV) on Dec. 15, 2026.'),
   ('Cosponsor', 'Sen. Deb Fischer (R-NE).'),
   ('What it does', 'A national suicide data system for public safety officers, with reports to Congress every two years. Peer support grants for fire and EMS. Training for therapists. Best practices for PTSD. The data can\'t be used to deny benefits.'),
   ('History', 'A House version passed in May 2021 (H.R. 1480, Reps. Ami Bera and Brian Fitzpatrick) but never became law. Reintroduced in 2021, 2023 and 2026.'),
   ('Still to confirm', 'The official bill text isn\'t posted yet. One summary lists 911 telecommunicators in the data system.'),
  ],
  quotes=[],
  timeline=[
   ('2017', 'At least 103 firefighters and 140 police officers die by suicide (243 total). 93 firefighters and 129 officers die in the line of duty (222 total). Ruderman Family Foundation, Apr. 2018.'),
   ('May 2021', 'The House passes the HERO Act (H.R. 1480).'),
   ('Aug. 2021', 'Senate version S. 2700 introduced. It does not pass.'),
   ('2023', 'Reintroduced again (S. 1925 / H.R. 4274).'),
   ('Dec. 15, 2026', 'Sen. Rosen announces the HERO Act again, with Sen. Fischer.'),
  ],
  actions=[
   ('Read it yourself', 'The receipts below go to the original sources. We\'ll add the official text when it posts.'),
   ('Share it', 'Send this to someone who runs a peer support team. Grants like this are written for them.'),
  ],
  videos=[],
  receipts=[
   ('Rosen announces bipartisan first responder mental health bill', 'rosen.senate.gov', 'Dec. 15, 2026', 'https://www.rosen.senate.gov/2026/12/15/rosen-introduces-bipartisan-bill-to-address-first-responder-mental-health/'),
   ('S. 5704 summary and sponsors', 'Quiver Quantitative (bill tracker)', 'Dec. 2026', 'https://www.quiverquant.com/bills/119/s-5704'),
   ('House passes HERO Act (2021)', 'JEMS', 'May 14, 2021', 'https://www.jems.com/issues/house-passes-hero-act-to-provide-mental-health-resources-to-first-responders/'),
   ('HERO Act reintroduced in the Senate (2021)', 'IAFF', 'Aug. 17, 2021', 'https://www.iaff.org/news/iaff-endorsed-hero-act-introduced-in-the-senate/'),
   ('HERO Act fact sheet', 'National Volunteer Fire Council', 'Feb. 2025', 'https://nvfc.org/wp-content/uploads/2025/02/HERO-Act-2025.pdf'),
   ('Police officers and firefighters are more likely to die by suicide than in the line of duty', 'Ruderman Family Foundation', 'Apr. 10, 2018', 'https://rudermanfoundation.org/white_papers/police-officers-and-firefighters-are-more-likely-to-die-by-suicide-than-in-line-of-duty/'),
  ],
  coverage=[], coverage_note='',
  updates=[('Dec. 17, 2026', 'Issue page opened. Waiting on the official bill text.'),
           ('Dec. 22, 2026', 'Added the 2017 suicide and line-of-duty numbers. Chief\'s Pulse Report episode on the HERO Act is finished and posts soon.')],
 ),
 dict(
  slug='south-carolina-h3404',
  kicker='South Carolina · H. 3404',
  title='"Extraordinary and Unusual"',
  status='Prefiled', status_note='S.C. House Labor, Commerce and Industry Committee; session starts January 2027',
  short=('In South Carolina, a mental injury without a physical injury is covered by workers\' comp only if the job conditions were "extraordinary and unusual" '
         'compared to the normal job. For a firefighter, a bad call is the normal job. H. 3404 would change that for PTSD after significant traumatic events.'),
  why=('The worse the job, the harder it is to prove. And the bill counts hearing as witnessing, but it doesn\'t cover dispatchers, whose whole job is hearing it.'),
  facts=[
   ('The bill', 'H. 3404, adding Section 42-9-50 to the S.C. Code. Prefiled Dec. 10, 2026 for the 2027 session.'),
   ('Sponsor', 'Rep. Tommy Pope (R-York).'),
   ('Who it covers', 'Law enforcement officers and firefighters employed by state or local government, including volunteers.'),
   ('Conditions', 'A PTSD diagnosis after a listed traumatic event. Clinical care through SCLEAP or SC FAST first. A doctor says you can\'t work.'),
   ('Benefits', 'Two-thirds of weekly wages, up to 500 weeks. Takes effect Jan. 1, 2029.'),
   ('Not covered', 'EMS (unless also a firefighter) and 911 dispatchers.'),
  ],
  quotes=[('"PTSD is a real thing."', 'Rep. Tommy Pope, Rock Hill Herald, 2016 (via WorkCompCentral)')],
  timeline=[
   ('2014', 'A version passes the S.C. House. It dies in the Senate.'),
   ('2015', 'A Senate companion dies in committee.'),
   ('2019', 'The S.C. Senate turns down S. 429.'),
   ('Jan. 2025', 'H. 3261 (Pope) is introduced and stays in committee.'),
   ('Dec. 10, 2026', 'H. 3404 prefiled for 2027.'),
  ],
  actions=[
   ('South Carolina firefighters', 'SC FAST peer support: 844-972-3278 (S.C. State Firefighters\' Association).'),
   ('Read the bill', '<a href="https://www.scstatehouse.gov/sess127_2027-2028/bills/3404">scstatehouse.gov: H. 3404</a>'),
  ],
  videos=[],
  receipts=[
   ('H. 3404 bill text and status', 'South Carolina General Assembly', 'Dec. 10, 2026', 'https://www.scstatehouse.gov/sess127_2027-2028/bills/3404'),
   ('H. 3261 (2025 version)', 'South Carolina General Assembly', 'Jan. 14, 2025', 'https://www.scstatehouse.gov/sess126_2025-2026/bills/3261.htm'),
   ('S.C. PTSD workers\' comp bill would cover officers and firefighters', 'Law Officer', 'Dec. 14, 2026', 'https://www.lawofficer.com/south-carolina-ptsd-workers-comp-bill/'),
   ('Legislator will continue fight for PTSD coverage', 'WorkCompCentral', 'Aug. 30, 2016', 'https://www.workcompcentral.com/news/article/id/0b3af44b6ff8d45e7364600fab008ce7e175ebc3'),
   ('SC FAST', 'S.C. State Firefighters\' Association', '', 'https://scfirefighters.org/advocacy/scfast/'),
  ],
  coverage=[
   ('S.C. bill would expand PTSD comp coverage', 'Business Insurance', 'https://www.businessinsurance.com/s-c-bill-would-expand-ptsd-comp-coverage-for-first-responders/'),
  ],
  coverage_note='',
  updates=[('Dec. 17, 2026', 'Issue page opened. The S.C. session starts in January.'),
           ('Dec. 22, 2026', 'Added to our roundup of bills that leave dispatchers out: <a href="/issues/dispatchers-left-out/">Who Keeps Leaving Dispatchers Out?</a>')],
 ),
 dict(
  slug='dispatchers-left-out',
  kicker='Roundup · Federal and 6 states',
  title='Who Keeps Leaving Dispatchers Out?',
  status='Pattern', status_note='Dispatchers left out of 5 bills we tracked. 2 states named them.',
  short=('Bill after bill says it covers "first responders." Then you read who it names, and the person who answers 911 is missing. '
         'Here is every bill we tracked this year, and whether it covers dispatchers.'),
  why=('Studies find probable PTSD in 17.6% to 24.6% of dispatchers, compared with 6.4% of firefighters. The people with some of the highest rates keep getting left off the list. '
       'If a bill says it covers first responders, read who it actually names.'),
  facts=[
   ('Federal S. 725', 'Would stop calling dispatchers "clerical." Passed the Senate unanimously. No House vote. LEFT OUT (so far).'),
   ('Florida SB 774 (2026)', 'Would have added 911 telecommunicators to Florida\'s first responder mental injury law. Passed the Senate 37-0. Died in the House, March 13, 2026. LEFT OUT.'),
   ('Vermont S. 306 (2026)', 'Would have created a PTSD presumption for 911 call takers and dispatchers. Introduced January 2026 and sent to committee. It did not become law. LEFT OUT.'),
   ('South Carolina H. 3404', 'Counts hearing a traumatic event as witnessing it, then covers only police and firefighters. LEFT OUT.'),
   ('Virginia HB 1313', 'Starts Jan. 1, 2027. Police and firefighters, including volunteers and volunteer EMS. Not dispatchers. LEFT OUT.'),
   ('New Jersey S2373/A2145', 'First Responders PTSD Protection Act, signed Jan. 15, 2026. Job protection for PTSD leave. Names "paid 9-1-1 first responder dispatchers." INCLUDED.'),
   ('Illinois SB 2770', 'No-cost first responder counseling. Public safety telecommunicators are on the list. INCLUDED.'),
  ],
  quotes=[],
  timeline=[
   ('Jan. 15, 2026', 'New Jersey signs its PTSD protection law. Dispatchers included.'),
   ('Jan. 2026', 'Vermont S. 306 introduced.'),
   ('Mar. 13, 2026', 'Florida SB 774 dies in the House after passing the Senate 37-0.'),
   ('Apr. 8, 2026', 'Virginia HB 1313 approved. Dispatchers not included.'),
   ('Dec. 10, 2026', 'South Carolina H. 3404 prefiled. Dispatchers not included.'),
   ('Dec. 22, 2026', 'Chief\'s Pulse Report episode finished.'),
  ],
  actions=[
   ('Send this to a dispatcher', 'Most of them have no idea how often they get left off the list.'),
   ('Read the bill', 'When a bill says "first responders," find the definition section. That\'s where you see who is really covered.'),
   ('Hurting?', 'Call or text 988. First responders, including dispatchers: Safe Call Now, 206-459-3020.'),
  ],
  videos=[],
  receipts=[
   ('S. 725 status', 'Congress.gov', '', 'https://www.congress.gov/bill/119th-congress/senate-bill/725'),
   ('Florida SB 774 (2026) bill history', 'The Florida Senate', 'Mar. 13, 2026', 'https://www.flsenate.gov/Session/Bill/2026/774'),
   ('Vermont S. 306 as introduced', 'Vermont General Assembly', 'Jan. 2026', 'https://legislature.vermont.gov/Documents/2026/Docs/BILLS/S-0306/S-0306%20As%20Introduced.pdf'),
   ('Vermont measure would expand PTSD benefits to 911 dispatchers', 'Business Insurance', 'Jan. 28, 2026', 'https://www.businessinsurance.com/vermont-bill-would-expand-ptsd-benefits-to-911-dispatchers/'),
   ('South Carolina H. 3404', 'South Carolina General Assembly', 'Dec. 10, 2026', 'https://www.scstatehouse.gov/sess127_2027-2028/bills/3404'),
   ('Virginia HB 1313 chaptered text (Acts 2026, ch. 465)', 'LegiScan', 'Apr. 8, 2026', 'https://legiscan.com/VA/text/HB1313/2026'),
   ('New Jersey adds job protections for first responders diagnosed with PTSD', 'Insurance Journal', 'Jan. 16, 2026', 'https://amp.insurancejournal.com/news/east/2026/01/16/854459.htm'),
   ('Illinois SB 2770 text', 'Illinois General Assembly', '', 'https://ilga.gov/ftp/legislation/104/SB/10400SB2770.htm'),
  ],
  research=['Lilly & Allen, 2015: probable PTSD in 17.6% to 24.6% of telecommunicators (cited in the 911.gov NG911 PTSD white paper).'],
  coverage=[], coverage_note='',
  updates=[('Dec. 22, 2026', 'Roundup page opened. More pages: <a href="/issues/911-dispatchers/">S. 725</a>, <a href="/issues/south-carolina-h3404/">South Carolina H. 3404</a>, <a href="/issues/new-year-new-laws/">Virginia and Illinois</a>.')],
 ),
 dict(
  slug='new-year-new-laws',
  kicker='Virginia HB 1313 · Illinois SB 2770',
  title='New Year, New Laws',
  status='Starts Jan. 1, 2027', status_note='Both laws are signed. Both take effect on New Year\'s Day.',
  short=('On Jan. 1, 2027, two states change the rules for first responders with PTSD. In Virginia, a line-of-duty call with no physical injury can count. '
         'In Illinois, coroners and medical examiners get the same no-cost counseling as other first responders.'),
  why=('You shouldn\'t have to be bleeding for it to count. Virginia fixes that, with limits. But neither law puts a yearly check-in in front of everybody. That\'s still the missing piece.'),
  facts=[
   ('Virginia: the bill', 'HB 1313, Del. Katrina Callsen (D). Acts 2026, chapter 465, approved Apr. 8, 2026. Amends Code of Virginia § 65.2-107.'),
   ('Virginia: what changes', 'Starting Jan. 1, 2027, a qualifying line-of-duty event with no physical injury can count for PTSD.'),
   ('Virginia: who', 'Law enforcement and firefighters, including volunteer firefighters and volunteer EMS. Dispatchers are not in it.'),
   ('Virginia: limits', 'Benefits up to 104 weeks from diagnosis. Nothing paid more than 4 years after the event. Only events on or after Jan. 1, 2027. No look-back.'),
   ('Illinois: the bill', 'SB 2770, Sen. Patrick Joyce (D). Sen. Erica Harriss (R) also sponsored it. Signed July 2026.'),
   ('Illinois: what changes', 'Starting Jan. 1, 2027, coroners, deputy coroners, medical examiners and deputy medical examiners get first responder mental health counseling with no deductible, copay or coinsurance.'),
   ('Illinois: dispatchers', 'Public safety telecommunicators are already on the Illinois list.'),
  ],
  quotes=[],
  timeline=[
   ('Apr. 8, 2026', 'Virginia HB 1313 approved (Acts 2026, ch. 465).'),
   ('July 2026', 'Illinois SB 2770 signed.'),
   ('Jan. 1, 2027', 'Both laws take effect.'),
  ],
  actions=[
   ('Work in Virginia or Illinois?', 'Ask your union or HR what changes for you on Jan. 1.'),
   ('Share it', 'Send this to your crew before New Year\'s.'),
  ],
  videos=[],
  receipts=[
   ('Virginia HB 1313 chaptered text (Acts 2026, ch. 465)', 'LegiScan', 'Apr. 8, 2026', 'https://legiscan.com/VA/text/HB1313/2026'),
   ('Virginia HB 1313 fiscal impact statement', 'Virginia Legislative Information System', '2026', 'https://lis.blob.core.windows.net/files/1215106.PDF'),
   ('Illinois SB 2770 text', 'Illinois General Assembly', '', 'https://ilga.gov/ftp/legislation/104/SB/10400SB2770.htm'),
   ('Joyce measure to expand counseling to coroners signed into law', 'Sen. Patrick Joyce', '2026', 'https://senatorpatrickjoyce.com/news/9-press-releases/454-joyce-measure-to-expand-mental-health-counseling-to-coroners-signed-into-law'),
   ('Harriss-sponsored measure signed into law', 'Sen. Erica Harriss', 'July 30, 2026', 'https://senatorericaharriss.com/senator-harriss-sponsored-measure-supporting-first-responder-mental-health-signed-into-law/'),
  ],
  coverage=[], coverage_note='',
  updates=[('Dec. 22, 2026', 'Issue page opened. Chief\'s Pulse Report episode is finished and posts before Jan. 1.')],
 ),

]

HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://chiefchucke.com/img/share-card.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Chief Chuck E Carroll. Different fire. Same fight.">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:type" content="website">
<meta property="og:url" content="https://chiefchucke.com{path}">
<link rel="icon" href="/img/logo-brain.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800&family=Lora:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
<link rel="stylesheet" href="/issues/issues.css">
</head>
<body>
<header>
  <div class="wrap nav">
    <a class="brand" href="/">Chief Chuck <span>E</span></a>
    <ul>
      <li><a href="/issues/">Issues</a></li>
      <li><a href="/check/">Check the Firefighter</a></li>
      <li><a href="/mayday/">MAYDAY</a></li>
      <li><a href="/#contact">Contact</a></li>
    </ul>
    <a class="sub" href="https://www.youtube.com/channel/UCFE0pry6X_5_MDpT0-U_sJw?sub_confirmation=1">Subscribe on YouTube</a>
  </div>
</header>
'''
FOOT = '''
<section class="crisis"><div class="wrap">
  <p><b>Hurting right now?</b> Call or text <b>988</b>. Veterans: 988, press 1. First responders: Safe Call Now, <b>206-459-3020</b>. You are not alone.</p>
</div></section>
<footer>
  <div class="wrap">
    <p>Chief Chuck E Carroll, CEO, The UnNormal Foundation. Nothing here is medical or legal advice. Every fact on these pages links to its source. See something wrong? Email <a href="mailto:Chief@MyUnNormalLife.com">Chief@MyUnNormalLife.com</a> and we'll fix it.</p>
    <p><a href="https://chiefchucke.com">chiefchucke.com</a> · <a href="https://myunnormallife.com">myunnormallife.com</a> · <a href="https://differentfiresamefight.com">differentfiresamefight.com</a> · <a href="https://drinkordrive.org">drinkordrive.org</a> · <a href="/privacy/">Privacy</a></p>
  </div>
</footer>
</body>
</html>
'''

def ext(url, text):
    return f'<a href="{E(url)}" target="_blank" rel="noopener">{text}</a>'

def page(i):
    o = [HEAD.format(title=E(i['title'] + ' — Issues — Chief Chuck E Carroll'), desc=E(i['short'][:300]), path=f"/issues/{i['slug']}/")]
    o.append(f'''<section class="ihero"><div class="wrap">
  <p class="crumbs"><a href="/issues/">&larr; All issues</a></p>
  <p class="kicker">{E(i['kicker'])}</p>
  <h1>{E(i['title'])}</h1>
  <p class="status"><span>{E(i['status'])}</span> {E(i['status_note'])}</p>
  <p class="lede">{E(i['short'])}</p>
  <nav class="jump"><a href="#videos">Videos</a><a href="#act">What you can do</a><a href="#receipts">Receipts</a><a href="#timeline">Timeline</a><a href="#updates">Updates</a></nav>
</div></section>
<main class="wrap ibody">
<section><h2>Why it matters</h2><p class="why">{E(i['why'])}</p>
<dl class="facts">''' + ''.join(f'<dt>{E(k)}</dt><dd>{E(v)}</dd>' for k, v in i['facts']) + '</dl>')
    if i['quotes']:
        o.append('<div class="quotes">' + ''.join(f'<blockquote>{E(q)}<cite>{E(c)}</cite></blockquote>' for q, c in i['quotes']) + '</div>')
    o.append('</section>')
    o.append('<section id="videos"><h2>Videos</h2>' + ('' if i['videos'] else '<p class="note">The Chief\'s Pulse Report episode on this issue is coming soon.</p>') + '<div class="vids">' + ''.join(
        f'<figure><div class="yt"><iframe src="https://www.youtube-nocookie.com/embed/{v}" title="{E(t)}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div><figcaption>{E(t)} <span>{E(d)}</span> · {ext("https://www.youtube.com/watch?v="+v, "Watch on YouTube")}</figcaption></figure>'
        for v, t, d in i['videos']) + '</div></section>')
    o.append('<section id="act" class="act"><h2>What you can do</h2><ol>' + ''.join(f'<li><b>{E(k)}</b> {v}</li>' for k, v in i['actions']) + '</ol></section>')
    o.append('<section id="receipts"><h2>Receipts</h2><p class="note">The original documents. Read them yourself.</p><ul class="rcpt">' + ''.join(
        f'<li>{ext(u, E(t))}<span>{E(s)}{(" · " + E(d)) if d else ""}</span></li>' for t, s, d, u in i['receipts']) + '</ul>')
    if i.get('research'):
        o.append('<h3>The research</h3><ul class="plain">' + ''.join(f'<li>{E(r)}</li>' for r in i['research']) + '</ul>')
    if i['coverage'] or i['coverage_note']:
        o.append('<h3>Who covered it</h3>')
        if i['coverage']:
            o.append('<ul class="rcpt">' + ''.join(f'<li>{ext(u, E(n))}<span>{E(d)}</span></li>' for n, d, u in i['coverage']) + '</ul>')
        if i['coverage_note']:
            o.append(f'<p class="note">{E(i["coverage_note"])}</p>')
    o.append('</section>')
    o.append('<section id="timeline"><h2>Timeline</h2><ol class="tl">' + ''.join(f'<li><time>{E(d)}</time><p>{E(t)}</p></li>' for d, t in i['timeline']) + '</ol></section>')
    o.append('<section id="updates"><h2>Updates</h2><ul class="upd">' + ''.join(f'<li><time>{E(d)}</time> {t}</li>' for d, t in i['updates']) + '</ul></section>')
    o.append('</main>' + FOOT)
    return ''.join(o)

def hub():
    o = [HEAD.format(title='Issues — Chief Chuck E Carroll', desc='The issues we are fighting for first responders, with the videos, the documents and the receipts in one place.', path='/issues/')]
    o.append('''<section class="ihero"><div class="wrap">
  <p class="kicker">Different fire. Same fight.</p>
  <h1>The Issues</h1>
  <p class="lede">What we're fighting for, where it stands, and the receipts. Every page has the videos, the original documents, and what you can do today.</p>
</div></section>
<main class="wrap ibody"><div class="cards">''')
    for i in ISSUES:
        o.append(f'''<a class="card" href="/issues/{i['slug']}/"><p class="kicker">{E(i['kicker'])}</p><h2>{E(i['title'])}</h2><p class="status"><span>{E(i['status'])}</span> {E(i['status_note'])}</p><p>{E(i['short'][:230].rsplit(' ',1)[0])}…</p><p class="more">Videos, receipts and what you can do &rarr;</p></a>''')
    o.append('</div></main>' + FOOT)
    return ''.join(o)

os.makedirs(ROOT, exist_ok=True)
open(os.path.join(ROOT, 'index.html'), 'w').write(hub())
for i in ISSUES:
    d = os.path.join(ROOT, i['slug']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(page(i))
print('built', len(ISSUES), 'issues')
