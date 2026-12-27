// จัดหน้า A4: ย้ายบล็อกจาก #flow ลงหน้าทีละบล็อก หัวข้อไม่ค้างท้ายหน้า และโค้ดยาวตัดข้ามหน้าได้
document.fonts.ready.then(() => {
  const flow = document.getElementById("flow"), foot = flow.dataset.foot, pages = [];
  let body;
  const add = () => {
    const page = document.createElement("section");
    page.className = "page";
    page.innerHTML = `<div class="body"></div><div class="foot"><span>${foot}</span><span class="r"><span>Python พื้นฐาน (204101)</span><span class="n"></span></span></div>`;
    document.body.append(page); pages.push(page); body = page.firstChild;
  };
  const over = () => {
    const last = body.lastElementChild;
    return last && last.getBoundingClientRect().bottom > body.getBoundingClientRect().bottom + 0.5;
  };
  add();
  for (const el of [...flow.children]) {
    if (el.classList.contains("newpage") && body.children.length) add();
    body.append(el);
    if (!over()) continue;
    if (el.classList.contains("src")) {           // โค้ดยาว: ตัดเมื่อหน้านี้ยังเหลืออย่างน้อย 8 บรรทัด
      const rest = el.cloneNode(false);
      while (over() && el.children.length) rest.prepend(el.lastElementChild);
      if (el.children.length >= 8) { add(); body.append(rest); continue; }
      el.append(...rest.children);
    }
    const move = [el];
    while (move[0].previousElementSibling && move[0].previousElementSibling.matches("h3, .keep")) move.unshift(move[0].previousElementSibling);
    if (move[0].previousElementSibling) { add(); body.append(...move); }
    if (over()) document.title = "OVERFLOW";
  }
  flow.remove();
  pages.forEach((p, i) => p.querySelector(".n").textContent = `${i + 1}/${pages.length}`);
  document.body.dataset.pages = pages.length;
  if (document.querySelector(".src div, .demo .in") && [...document.querySelectorAll(".src div")].some(d => d.scrollWidth > d.clientWidth + 1)) document.title = "WIDE";
});
