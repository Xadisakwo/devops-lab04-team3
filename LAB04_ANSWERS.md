
Q1.1 การเพิ่มเพื่อนเป็น Collaborator ต่างจากการให้เพื่อน Fork repository อย่างไร แบบใดเหมาะกับทีมภายในองค์กร

Answer : Collaborator คือการให้สิทธิ์สมาชิกทำงานบน repository กลางร่วมกันโดยตรง ส่วน Fork คือการคัดลอก repository ไปไว้ที่บัญชีส่วนตัวก่อนแล้วค่อยส่ง PR กลับมา แบบ Collaborator เหมาะกับทีมภายในองค์กรมากกว่า เพราะทำงานร่วมกันบนโค้ดชุดเดียวได้สะดวกและรวดเร็ว

Q2.1 วางข้อความ error ที่ได้ และอธิบายว่าทำไมทีม DevOps จึงห้าม push ตรงเข้า main แม้ผู้ push จะเป็นเจ้าของ
repository

Answer : remote: error: GH013: Repository rule violations found for refs/heads/main.
remote: - Changes must be made through a pull request.
! [remote rejected] main -> main (push declined due to repository rule violations)

ห้าม push ตรงเข้า main เพื่อป้องกันความผิดพลาดจากมนุษย์ และบังคับให้โค้ดทุกชุดต้องผ่านการตรวจสอบ (Code Review และเทสต์) ผ่าน PR ก่อนรวมเข้าโค้ดหลักเสมอ

Q3.1 Pull Request ต่างจากการสั่ง git merge ในเครื่องตัวเองอย่างไร ระบุสิ่งที่ PR ให้ทีมแต่ git merge ไม่ให้ อย่างน้อย 2 ข้อ

Answer : git merge เป็นการรวมโค้ดบนเครื่องตัวเองทันทีโดยไม่มีคนตรวจ ส่วน PR เป็นการขอรวมโค้ดบน GitHub เพื่อให้ทีมตรวจสอบก่อน สิ่งที่ PR ให้เพิ่มคือ 1) การทำ Code Review คอมเมนต์รายบรรทัด 2) การบังคับใช้กฎตรวจสอบคุณภาพและรัน CI อัตโนมัติก่อน merge และ 3) เก็บประวัติการตรวจสอบย้อนหลัง

Q4.1 คัดลอก comment ที่กลุ่มเขียนใน review มา 2 ตัวอย่าง และบอกว่าผู้เขียนแก้อะไรตาม comment นั้น

Answer : 1.ตัวอย่างที่ 1 (PR ของ `feature/average` โดย `@Xadisakwo`):**
   * **Comment:ยังไม่มีเทสต์กรณีส่ง list ว่างเข้าไปครับ เพราะหากส่ง [] เข้ามา ฟังก์ชันจะโยน ValueError ออกมา รบกวนช่วยเพิ่ม with self.assertRaises(ValueError): average([]) ใน test_average เพื่อตรวจสอบการทำงานเมื่อเกิดข้อผิดพลาดด้วยครับ
   สิ่งที่ผู้เขียนแก้: เพิ่มเทสต์กรณี list ว่าง `with self.assertRaises(ValueError): average([])` ในเมธอด `test_average` ของไฟล์ `test_calculator.py` แล้ว commit และ push ขึ้น PR

2. ตัวอย่างที่ 2 (PR ของ `feature/percent` โดย `@thanakiadp-boop`):**
   Comment:ใน test_percent มีเฉพาะกรณีปกติ ยังขาดเทสต์กรณีที่ whole เป็น 0 ครับ เพราะถ้าตัวหารเป็น 0 ฟังก์ชันจะเกิด error รบกวนช่วยเพิ่ม with self.assertRaises(ValueError): percent(25, 0) เพื่อยืนยันว่าโค้ดดักจับข้อผิดพลาดได้ถูกต้องครับ
   สิ่งที่ผู้เขียนแก้:เพิ่มเทสต์กรณีตัวหารเป็นศูนย์ `with self.assertRaises(ValueError): percent(25, 0)` ในเมธอด `test_percent` ของไฟล์ `test_calculator.py` แล้ว commit และ push ขึ้น PR

Q4.2 ผู้เขียน PR กด Approve PR ของตัวเองได้หรือไม่ ทำไม GitHub จึงออกแบบแบบนั้น

Answer : ไม่ได้ GitHub ออกแบบเช่นนี้เพื่อป้องกันอคติจากการตรวจงานตัวเอง (Confirmation Bias) และบังคับให้มีคนอื่นช่วยตรวจสอบหาจุดบกพร่องก่อนรวมโค้ด

Q5.1 ทำไมจึงเกิด conflict ทั้งที่แต่ละคนเขียนฟังก์ชันคนละตัว ระบุบรรทัดที่ชนกัน

Answer : เกิด conflict เพราะทุกคนแก้ไขไฟล์เดียวกันในตำแหน่งบรรทัดเดียวกัน โดยชนกันที่ 1) ท้ายไฟล์ calculator.py (ต่อจากฟังก์ชัน power) 2) บรรทัด import ใน test_calculator.py และ 3) ท้ายคลาส TestCalculator ใน test_calculator.py (ต่อจาก test_power)

Q5.2 ถ้าผู้แก้ conflict เลือกเก็บแค่โค้ดของตนเองแล้ว push ทีมจะรู้ได้อย่างไร และในสัปดาห์ที่ 5 CI
จะช่วยจับปัญหานี้ได้อย่างไร

Answer : ทีมจะรู้ได้จากหน้า Files changed ใน PR ที่แสดงแถบสีแดงว่าโค้ดเพื่อนถูกลบ รวมถึงจำนวนเทสต์บน main ที่หายไปและประวัติใน git blame ส่วน CI จะช่วยจับปัญหาโดยการรันเทสต์อัตโนมัติแล้วแจ้ง error ทันทีหากโค้ดหรือเทสต์ขาดหายไป พร้อมบล็อกไม่ให้กด merge

Q5.3 เสนอวิธีทำงานที่ช่วยลด conflict อย่างน้อย 2 วิธี (เชื่อมกับ Trunk-based Development ในสไลด์)

Answer : 1. แตก branch ขนาดเล็กและรีบ merge เข้า main ให้เร็ว (Short-lived branches) 
	2. ดึงโค้ดล่าสุดจาก origin/main มาอัปเดตใน branch ตัวเองบ่อยๆ ระหว่างทำงาน และ 3) แยกไฟล์โค้ดตามโมดูลแทนการเขียนรวมในไฟล์เดียว

Q6.1 วางผล git log --oneline --graph --all และ git shortlog -sn HEAD หลัง merge PR ทั้งหมดและออก Release แล้ว

Answer : *   ba33e69 (HEAD -> main, tag: v2.0.0, origin/main, origin/HEAD, docs/answers) Merge pull request #1 from Xadisakwo/feature/modulo
|\
| *   e0dd6da Merge remote-tracking branch 'origin/main' into feature/modulo
| |\
| |/
|/|
* |   c8173a0 Merge pull request #4 from Xadisakwo/feature/maximum
|\ \
| * \   8ae3be8 Merge remote-tracking branch 'origin/main' into feature/maximum
| |\ \
| |/ /
|/| |
* | |   64635bd Merge pull request #3 from Xadisakwo/feature/percent
|\ \ \
| * \ \   7b210cb Merge remote-tracking branch 'origin/main' into feature/percent
| |\ \ \
| |/ / /
|/| | |
| * | | 33274eb (origin/feature/percent) test: เพิ่มเทสต์ percent กรณีที่ whole = 0
| * | | 9a04a18 feat: เพิ่มฟังก์ชัน percent พร้อมเทสต์
| | * | c5a5b81 test: เพิ่มเทสต์ maximum len(numbers) == 0
| | * | adf2c5b (origin/feature/maximum) feat: เพิ่มฟังก์ชัน maximum พร้อมเทสต์
| |/ /
|/| |
* | |   abc4674 Merge pull request #2 from Xadisakwo/feature/average
:
*   ba33e69 (HEAD -> main, tag: v2.0.0, origin/main, origin/HEAD, docs/answers) Merge pull request #1 from Xadisakwo/feature/modulo
|\
| *   e0dd6da Merge remote-tracking branch 'origin/main' into feature/modulo
| |\
| |/
|/|
* |   c8173a0 Merge pull request #4 from Xadisakwo/feature/maximum
|\ \
| * \   8ae3be8 Merge remote-tracking branch 'origin/main' into feature/maximum
| |\ \
| |/ /
|/| |
* | |   64635bd Merge pull request #3 from Xadisakwo/feature/percent
|\ \ \
| * \ \   7b210cb Merge remote-tracking branch 'origin/main' into feature/percent
| |\ \ \
| |/ / /
|/| | |
| * | | 33274eb (origin/feature/percent) test: เพิ่มเทสต์ percent กรณีที่ whole = 0
| * | | 9a04a18 feat: เพิ่มฟังก์ชัน percent พร้อมเทสต์
| | * | c5a5b81 test: เพิ่มเทสต์ maximum len(numbers) == 0
| | * | adf2c5b (origin/feature/maximum) feat: เพิ่มฟังก์ชัน maximum พร้อมเทสต์
| |/ /
|/| |
* | |   abc4674 Merge pull request #2 from Xadisakwo/feature/average
|\ \ \
| |/ /
|/| |
| * | fb20eba (origin/feature/average, feature/average) feat: เพิ่มเทสต์ average กรณี list ว่าง
| * | f4d3c8f feat: เพิ่มฟังก์ชัน average พร้อมเทสต์
|/ /
| * 0dc7e8f test: เพิ่มเทสต์ modulo เมื่อตัวหารเป็น 0
| * 8ad5d45 (origin/feature/modulo) feat: เพิ่มฟังก์ชัน modulo พร้อมเทสต์
|/
* 84a2c91 chore: เริ่มโปรเจกต์จากโค้ด Lab 03

4  Xadisakwo
     4  adisakwo-cloud
     3  Chanatip Nualprachak
     3  Suwanee Srimusnthong
     2  thanakiadp-boop


Q6.2 ในสัปดาห์ที่ 5 จะเพิ่ม GitHub Actions รันเทสต์ทุก PR และตั้ง Ruleset ข้อ "Require status checks to pass"
ขั้นตอนใดในแล็บนี้ที่ CI จะทำแทนคนได้ และขั้นตอนใดที่ยังต้องใช้คน review

Answer : CI ทำแทนคนได้ในขั้นตอนการดึงโค้ดมารัน Unit Test (unittest) และการตรวจรูปแบบโค้ดหรือเครื่องหมาย conflict ตกค้าง ส่วนคนยังต้อง review เรื่องความถูกต้องของตรรกะ กรณีทดสอบที่ตกหล่น (Edge cases)ความอ่านง่ายของโค้ด และคำอธิบายใน PR

