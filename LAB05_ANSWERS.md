Lab 05 คำตอบกลุ่ม (ทีม )
##Q0 บันทึกตารางบทบาทของกลุ่ม (ชื่อ, username GitHub, บทบาท, บทบาท Code Review, ผู้รีวิว)
Answer : | ลำดับ | ชื่อ-สกุล | username GitHub | บทบาทเพิ่มเติม | บทบาท Code Review (ส่วนที่ 2) | การ์ดส่วนที่ 1 | PR ที่ต้องรีวิว |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 |นายชนาธิป นวลประจักษ์ | | Maintainer | Maintainer | - | PR การ์ด Y (ส่วนที่ 1) |
| 2 |นายธนเกียรติ เปรมมุณี | | Scribe | Author | X | PR เตรียม README (ส่วนที่ 0) และ PR จาก fork ของกลุ่มคู่ (ส่วนที่ 3) |
| 3 |นางสาวสุวณี ศรีเหมือนทอง | | Issue keeper | Reviewer 1 | Y | PR cart.py (ส่วนที่ 2) |
| 4 |นายอดิศักดิ์ ว่องย่อง | | Fork lead | Reviewer 2 | - | PR การ์ด X (ส่วนที่ 1) และ PR cart.py (ส่วนที่ 2) |

##Q0.1 issue ปิดเองหลัง merge หรือไม่ (ถ้าไม่ ระบุสาเหตุ) และการเปิด Issue ก่อนเริ่มงานแล้วผูกกับ PR ด้วย Closes #n ช่วยทีมอย่างไรเมื่อย้อนดูประวัติในอีก 3 เดือน
Answer : ปิดเองหรือไม่ : ปิดเองอัตโนมัติ (หากไม่ปิด มักเกิดจากการพิมพ์คำสั่ง Closes #<เลข Issue> ผิดรูปแบบ, ลืมใส่, หรือ merge เข้า branch ที่ไม่ใช่ default branch (main)) 
ประโยชน์เมื่อย้อนดูประวัติในอีก 3 เดือน : ช่วยให้ทีมสามารถตรวจสอบย้อนกลับ (traceability) ได้ทันทีว่าโค้ดหรือการเปลี่ยนแปลงใน PR นั้นทำขึ้นเพื่อแก้ปัญหาหรือเพิ่มฟีเจอร์อะไร ใครเป็นคนทำ ใครเป็นคนรีวิว และมีการพูดคุยตัดสินใจกันอย่างไรในตอนนั้น ทำให้เข้าใจบริบทของโปรเจกต์ได้ง่ายขึ้น


##Q1.1 บันทึกตารางด้านบน และอธิบายว่าทำไม X และ Y จึงเกิด conflict ทั้งที่ทำงานคนละ branch และจะป้องกันได้อย่างไร
Answer : | รอบ | ผู้ถือการ์ด X / Y | PR ที่เกิด conflict (#) | แก้ที่ไหน | ข้อความสุดท้ายที่ตกลงใช้ และเหตุผล |
| :--- | :--- | :--- | :--- | :--- |
| 1 power | X: นายธนเกียรติ เปรมมุณี  #13 การ์ด X> | เว็บ |https://github.com/Xadisakwo/devops-lab04-team3/pull/13 <br> 
    2. XJPA |Y: นางสาวสุวณี ศรีเหมือนทอง | #14 การ์ด Y> | เว็บ | https://github.com/Xadisakwo/devops-lab04-team3/pull/14
    power เพราะ แสดงถึงความเข้มแข็ง ต่อสู้ |

* **ทำไม X และ Y จึงเกิด conflict ทั้งที่ทำงานคนละ branch:** เพราะทั้ง X และ Y แตก branch ออกจาก `main` เดียวกัน แล้วต่างคนต่างไปแก้ไขข้อความใน **บรรทัดเดียวกันของไฟล์เดียวกัน (`README.md`)** เมื่อ PR ของ X ถูก merge เข้า `main` ไปก่อน ทำให้ `main` เปลี่ยนแปลงไป เมื่อจะ merge PR ของ Y ระบบ Git จึงไม่รู้ว่าควรเก็บข้อความของใครไว้ จึงเกิด conflict ขึ้น
* **วิธีป้องกัน:** สื่อสารกันในทีมให้ชัดเจนก่อนเริ่มงาน แบ่งหน้าที่ไม่ให้แก้ไฟล์หรือบรรทัดเดียวกันพร้อมกัน และหมั่น `git pull` อัปเดต branch จาก `main` ล่าสุดอยู่เสมอ
##Q1.2 ใบงานที่ 4 แก้ conflict ในเครื่อง ครั้งนี้แก้บนเว็บ แบบใดเหมาะเมื่อ conflict เกิดในโค้ดที่ต้องรันเทสต์ก่อน push เพราะอะไร
Answer : การแก้ conflict ในเครื่อง เหมาะสมกว่า เพราะการแก้ในเครื่องช่วยให้เราสามารถใช้เครื่องมืออย่าง VS Code ตรวจดูความถูกต้อง รันโค้ด หรือรัน unit test เพื่อยืนยันว่าโค้ดที่รวมแล้วทำงานได้ปกติและไม่มี bug ก่อนที่จะ commit และ push กลับขึ้นไปบน GitHub
##2.1 บันทึกตารางการรีวิว 6 จุดพร้อมลิงก์ PR และบอกว่าจุดใดที่กลุ่มหาไม่พบจนกว่าจะรันโค้ดจริงAnswer :
##2.2 ถ้า key ในโค้ดเป็นของจริง การลบบรรทัดนั้นใน commit ใหม่เพียงพอหรือไม่ ต้องท ำอะไรเพิ่ม
Answer : ไม่เพียงพอ เพราะ Git จะยังเก็บประวัติของ commit เก่าที่มี key นั้นหลุดอยู่ ทำให้ใครก็ตามที่เข้าถึง repo สามารถย้อนดูประวัติ commit และขโมย key ไปใช้ได้ สิ่งที่ต้องทำเพิ่ม :
1.	ยกเลิก/เปลี่ยน key ทันที (Revoke / Rotate key) ที่ฝั่งผู้ให้บริการ API เพื่อไม่ให้ key เก่าถูกนำไปใช้งานได้อีก
2.	ลบ key ออกจากประวัติของ Git (เช่น ใช้ git filter-repo หรือ BFG Repo-Cleaner)
3.	นำ key ไปเก็บไว้ใน Environment Variable หรือไฟล์ .env แล้วเพิ่ม .env ลงใน .gitignore

##2.3 กลุ่มเลือก merge แบบใด เพราะอะไร และวิธีนี้ท ำให้กราฟใน Insights → Network ต่างจากวิธีอื่นอย่างไร
Answer : **วิธี merge ที่เลือก:** Squash and merge
* **เหตุผล:** เพราะใน PR ของ `cart.py` มีการ commit แก้ไขหลายรอบตามผล Code Review การใช้ Squash and merge จะช่วยรวมทุก commit ย่อยให้เหลือเป็น **commit เดียว** ก่อนรวมเข้า `main` ทำให้ประวัติบน `main` สะอาด อ่านง่าย และเข้าใจได้ว่าฟีเจอร์นี้จบใน commit เดียว
* **ความแตกต่างของกราฟใน Insights → Network:** เส้นกราฟของ branch `main` จะเป็นเส้นตรงเรียบร้อย ไม่มีเส้นแตก-รวม (merge bubble) ให้ดูรกเหมือนแบบ Create a merge commit และมีจำนวนจุด commit น้อยกว่าแบบ Rebase and merge
##3.1 บันทึกตารางด้านบน และอธิบายว่า remote origin กับ upstream ชี้ไปที่ใด ใช้ทำอะไร
Answer :| repo ของเรา (เจ้าของ) | repo ที่เราไปช่วย (contributor) |
| :--- | :--- |
| จุดผิดที่ใส่ไว้: <ระบุคำผิดที่ใส่ใน README.md> | กลุ่ม / ลิงก์ fork: <เลขกลุ่มคู่ / URL fork ของเรา> |
| Issue #: #<เลข Issue ของเรา> | branch บน fork: `fix/readme-typo` |
| PR จากกลุ่มที่ / #: กลุ่ม <เลขกลุ่มคู่> / #<เลข PR> | PR ไป upstream #: #<เลข PR ที่ส่งไปกลุ่มคู่> |

* **`origin`:** ชี้ไปที่ repository ที่เรา **Fork** มาไว้ในบัญชี GitHub ของตัวเอง (เรามีสิทธิ์เขียน) ใช้สำหรับ `git push` งานที่แก้เสร็จแล้วขึ้นไปเก็บไว้บนบัญชีของเรา
* **`upstream`:** ชี้ไปที่ repository **ต้นฉบับ** ของกลุ่มคู่หรือเจ้าของโปรเจกต์ (เราไม่มีสิทธิ์เขียนโดยตรง) ใช้สำหรับ `git fetch` หรือ `git pull` เพื่อดึงโค้ดอัปเดตล่าสุดจากต้นฉบับมาซิงก์กับเครื่องและ fork ของเรา
##3.2 ทำไม Approve ของผู้ร่วมพัฒนาจาก fork จึงไม่ท ำให้ PR ผ่าน Ruleset ของกลุ่มเจ้าของ
Answer : เพราะผู้ร่วมพัฒนาจาก fork ไม่ได้มีสถานะเป็น Collaborator หรือสมาชิกที่มีสิทธิ์เขียน (Write access) ใน repository ของกลุ่มเจ้าของ ระบบป้องกันของ GitHub (Ruleset) จึงจะนับเฉพาะการ Approve จากคนที่มีสิทธิ์ Write/Maintain ใน repo นั้นเท่านั้น เพื่อความปลอดภัยและป้องกันไม่ให้บุคคลภายนอกมาอนุมัติโค้ดกันเอง
##4.1 branching strategy ที่กลุ่มเลือกพร้อมเหตุผล และตัวอย่างชื่อ branch 2 ชื่อ
Answer : โครงงานกลุ่มจะใช้: [x] GitHub Flow [ ] Git Flow [ ] Trunk-based เพราะ: ขั้นตอนไม่ซับซ้อน (มี `main` เป็นหลัก แตก feature branch สั้นๆ → เปิด PR → รีวิว → merge) เหมาะกับทีมขนาดเล็กที่ต้องทำงานร่วมกันและส่งงานบ่อยๆ 
**ตัวอย่างชื่อ branch 2 ชื่อ** (รูปแบบ `<ประเภท>/<เลขIssue>-<คำอธิบายสั้น>`): 
1. `feature/12-login-page`
 2. `fix/15-calculate-total`

##4.2 วางผล git log --oneline --graph -15 หลัง merge PR ทั้งหมดของแล็บนี้แล้ว
Answer : *   fadd79d (HEAD -> docs/lab05-answers, origin/main, origin/docs/lab05-reflection-050, origin/HEAD, main) Merge pull request #19 from tinnapatch-lang/fix/readme-typo
|\
| * 23fee0c docs: แก้คำผิดในหัวข้อวิธีทำงานของทีม
|/
*   e94e0f3 Merge pull request #17 from Xadisakwo/docs/typo-for-lab
|\
| * 5c2d0e3 docs: เพิ่มคำผิด 1 จุดในหัวข้อวิธีทำงานของทีม
* |   3f9662e Merge pull request #16 from Xadisakwo/feature/cart-total
|\ \
| |/
|/|
| * f2c95d3 (origin/feature/cart-total, feature/cart-total) fix: เปลี่ยนชื่อตัวแปรให้สื่อความหมาย และดักกรณีข้อมูลไม่ครบ/ติดลบ
| * 88dc062 update
* |   89e842a Merge pull request #12 from Xadisakwo/docs/team-info
|\ \
| |/
|/|
| *   510cc19 Merge branch 'main' into docs/team-info
| |\
| |/
|/|
* |   16432e3 Merge pull request #14 from Xadisakwo/feature/team-name-y
|\ \
| * | 08a8a6c (origin/feature/team-name-y) Update README.md
:
*   fadd79d (HEAD -> docs/lab05-answers, origin/main, origin/docs/lab05-reflection-050, origin/HEAD, main) Merge pull request #19 from tinnapatch-lang/fix/readme-typo
|\
| * 23fee0c docs: แก้คำผิดในหัวข้อวิธีทำงานของทีม
|/
*   e94e0f3 Merge pull request #17 from Xadisakwo/docs/typo-for-lab
|\
| * 5c2d0e3 docs: เพิ่มคำผิด 1 จุดในหัวข้อวิธีทำงานของทีม
* |   3f9662e Merge pull request #16 from Xadisakwo/feature/cart-total
|\ \
| |/
|/|
| * f2c95d3 (origin/feature/cart-total, feature/cart-total) fix: เปลี่ยนชื่อตัวแปรให้สื่อความหมาย และดักกรณีข้อมูลไม่ครบ/ติดลบ
| * 88dc062 update
* |   89e842a Merge pull request #12 from Xadisakwo/docs/team-info
|\ \
| |/
|/|
| *   510cc19 Merge branch 'main' into docs/team-info
| |\
| |/
|/|
* |   16432e3 Merge pull request #14 from Xadisakwo/feature/team-name-y
|\ \
| * | 08a8a6c (origin/feature/team-name-y) Update README.md
| * |   7e07e35 docs: ตั้งชื่อทีม (การ์ด Y)
| |\ \
| |/ /
|/| |
* | |   34ba6ed Merge pull request #13 from Xadisakwo/feature/team-name-x
|\ \ \
| * | | b03629f (origin/feature/team-name-x, feature/team-name-x) docs: ตั้งชื่อทีม (การ์ด X)
|/ / /
| * / 31a999e docs: ตั้งชื่อทีม (การ์ด Y)
|/ /

