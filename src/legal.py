"""Copy for /privacy and /terms. Each section is (id, heading, [blocks]).
A block is a string (paragraph) or a list (bullets). HTML is allowed."""
EMAIL = 'info@creatorstudiobyrfs.com'
MAIL = f'<a class="ml" href="mailto:{EMAIL}">{EMAIL}</a>'
UPDATED = '1 January 2027'

PRIVACY = [
 ('who-we-are', 'Who we are', [
  'Creators’ Studio by Ramanaidu (“Creators’ Studio”, “we”, “us”) is a program of Ramanaidu Film School in association with Melbourne MAMA Creative Space, which built and operates it at Ramanaidu Studios, Jubilee Hills, Hyderabad.',
  f'This policy explains what personal data we collect through creatorstudiobyrfs.com and during the cohort, and what we do with it. For any privacy question, write to {MAIL}.']),
 ('what-we-collect', 'What we collect', [
  '<b>When you apply:</b> your full name, email address, the kind of creator you want to become, your Instagram or YouTube link if you share one, the challenges you describe, the time you applied and the page you applied from.',
  '<b>If you move forward in selection:</b> any further details we ask for and you choose to give, such as a phone or WhatsApp number, your city, your work, your answers and a sample video.',
  '<b>If you join the cohort:</b> enrolment, attendance and payment records, and the photos, video, audio and other content made during the cohort, which may include your name, image, voice and work.',
  '<b>When you browse:</b> our hosting provider may log basic technical data such as your IP address, browser and the pages requested, to run and protect the site.']),
 ('how-we-use-it', 'How we use it', [[
  'To review your application, select the cohort and email you about next steps.',
  'To run classes, shoots, mentorship, guest lectures, feedback and brand projects.',
  'To process tuition and keep the records the law requires.',
  'To market and promote Creators’ Studio with content created or shot within the cohort, as explained in the next section.',
  'To keep the site, the studio and our participants safe, and to meet legal duties.']]),
 ('marketing-consent', 'Photos, video and marketing', [
  'We film and photograph classes, shoots and events. <b>By joining the cohort, you consent by default to our using content created or shot within it, including your name, image, voice and work, for marketing and promotion.</b> This covers our website, social media, advertisements, press, brochures and presentations.',
  f'The <a class="ml" href="/terms#cohort-content">Terms &amp; Conditions</a> explain who owns this content. Applying alone does not give us this consent. If you have a concern about a particular photo or video, write to {MAIL}.']),
 ('sharing', 'Who we share it with', [
  'We do not sell your personal data. We share it only where needed, with:',
  ['Ramanaidu Film School, Ramanaidu Studios and Melbourne MAMA Creative Space, and the mentors and team who run the program.',
   'Service providers who work for us. Applications are stored in Google Sheets, and the website is hosted on Vercel.',
   'Brands, when a concept or video of yours is pitched to them as part of the program.',
   'Authorities or advisers, where the law requires it or to protect legal rights.'],
  'Some providers may store data on servers outside India.']),
 ('cookies', 'Cookies and outside content', [
  'This site does not set advertising or analytics cookies. Some brand logos on our home page load from those brands’ own websites, which can then see your IP address. Links to other sites are covered by those sites’ own policies.']),
 ('keeping-data', 'How long we keep it, and security', [
  'We keep application and participant details only as long as we need them for the purposes above or as the law requires, and then delete them. Cohort content may be kept and used for as long as we own it.',
  'We limit access to the people who need it and use reasonable safeguards. No online system is completely secure, so please do not send sensitive information through the application form.']),
 ('your-rights', 'Your rights', [
  'You can ask us to:',
  ['tell you what personal data we hold about you, and how it is used;',
   'correct, complete or update it;',
   'delete it, where we have no legal reason to keep it;',
   'stop using your personal data where we rely on your consent. This applies from then on and does not undo earlier use.'],
  f'Write to {MAIL} from the email address you applied with. Please raise complaints with us first. You may also have the right to complain to the Data Protection Board of India under the Digital Personal Data Protection Act, 2023.']),
 ('under-18', 'If you are under 18', [
  'If you are under 18, a parent or legal guardian must apply for you and give consent, including for filming and marketing use.']),
 ('changes', 'Changes to this policy', [
  'We may update this policy. The date at the top shows the latest version, and we will email current participants about important changes.']),
]

TERMS = [
 ('agreement', 'Agreeing to these terms', [
  'These terms apply when you use creatorstudiobyrfs.com, apply to Creators’ Studio by Ramanaidu, or take part in a cohort. “Creators’ Studio”, “we” and “us” mean the program run by Ramanaidu Film School in association with Melbourne MAMA Creative Space.',
  'By using the site, applying or joining, you accept these terms and our <a class="ml" href="/privacy">Privacy Policy</a>. If you are selected, you will also sign an enrolment agreement. If it differs from this page, the signed agreement applies.']),
 ('applying', 'Applying and selection', [[
  'Applying is free, and does not guarantee a place.',
  'Your answers must be true, and your own.',
  'We decide who joins through formal selection, and our decision is final.',
  'If you are under 18, a parent or legal guardian must apply and sign for you.']]),
 ('tuition', 'Tuition and refunds', [
  'Tuition is paid only after formal selection. We will tell you the amount, the payment schedule, and the cancellation and refund terms in writing before you pay.']),
 ('cohort-content', 'Content made in the cohort belongs to us', [
  '<b>All content created or shot within the cohort is owned by Creators’ Studio.</b> This includes video, photos, audio, scripts, concepts, edits, raw footage and behind-the-scenes material made in classes, on shoots, at Ramanaidu Studios, with our equipment or for cohort assignments.',
  'By joining, you assign to us all rights in this content as it is created, including copyright, worldwide and for the full term of copyright. Your enrolment agreement, which you sign before the cohort starts, records this assignment and what you receive in return.',
  'Work you made before the cohort, or make outside it without our classes, studio or equipment, stays yours.',
  f'To use cohort content outside the program, including for paid work, ask us first at {MAIL}. Posts on your own channels that are part of the cohort’s assignments are allowed.']),
 ('marketing-consent', 'Your consent to marketing use', [
  '<b>By joining the cohort, you give this consent by default.</b> We may use content created or shot within the cohort, along with your name, image, voice, likeness, social media handle and feedback, to market and promote Creators’ Studio, Ramanaidu Film School, Ramanaidu Studios and Melbourne MAMA Creative Space.',
  'We may edit this content and use it in any media, including our website, social media, advertisements, press and events, without further approval or payment. Your rights under data protection law still apply, and are set out in our <a class="ml" href="/privacy#your-rights">Privacy Policy</a>.']),
 ('education-materials', 'Our education materials', [
  '<b>All content education materials provided by Creators’ Studio are owned by Ramanaidu Film School in association with Melbourne MAMA Creative Space.</b> This includes the syllabus, modules, presentations, worksheets, templates, recordings, masterclasses and guest lectures.',
  'You may use them for your own learning during and after the cohort. Without our written permission, you may not:',
  ['copy, share, publish, sell or upload them;',
   'record classes, mentors or guest speakers;',
   'use them to teach or to create another course.']]),
 ('brand-work', 'Working with brands', [
  'We share your idea with a brand when we are confident in it, and the brand decides whether to go ahead. Each brand project may have its own written terms on payment, approvals and usage. Paid partnerships must be disclosed as advertising rules require.',
  'Brand names and logos on this site belong to their owners.']),
 ('conduct', 'On the lot and in class', [
  'Ramanaidu Studios is a working film lot. You agree to:',
  ['follow safety, security and crew instructions;',
   'take care of equipment and spaces, and pay for damage you cause through misuse or carelessness;',
   'not film or share other productions, artists, sets or confidential information you come across;',
   'treat everyone with respect. Harassment, discrimination and unsafe behaviour are not allowed;',
   'create only original, lawful content, and get permission for any music, footage, people or places you use.'],
  'We may suspend or remove anyone who breaks these rules.']),
 ('no-guarantee', 'Results are not guaranteed', [
  'We teach, mentor and give you a place to create. We do not promise followers, income, brand deals, employment, incubation or partnership. Creator earnings and market figures on this site are estimates from third parties, and the creators on our “Creators who made it big” page are case studies, not our alumni or partners.']),
 ('program-changes', 'Changes to the program', [
  'We may change dates, mentors, guest speakers, locations or sessions when we need to. We will tell participants as early as we can.']),
 ('website', 'Using this website', [
  'The text, design, images, film and logos on this site belong to us or our licensors. Please do not copy them for commercial use, misuse the forms, or try to disrupt the site. Classroom images marked as concepts are AI-generated and do not show the actual facilities.']),
 ('liability', 'Our responsibility to you', [
  'As far as the law allows, we are not responsible for indirect losses, lost income, loss of personal belongings, or the actions of brands, platforms or other third parties. Nothing in these terms limits responsibility that cannot be limited by law.']),
 ('law', 'Law, changes and contact', [
  'These terms are governed by the laws of India, and the courts in Hyderabad, Telangana have jurisdiction. We may update them, and the date at the top shows the latest version. A signed enrolment agreement changes only if both sides agree.',
  f'Questions? Write to {MAIL}.']),
]
