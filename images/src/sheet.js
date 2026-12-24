// เติมเลขบรรทัดและแถบสถานะให้รูปสรุปทุกบท (ชื่อไฟล์มาจาก data-file ของ .sheet)
const sheet = document.querySelector(".sheet");
const gutter = document.createElement("div");
gutter.className = "gutter";
for (let n = 0; n <= 26; n++) {
  const line = document.createElement("span");
  line.textContent = n;
  if (n === 2 || n === 3) line.className = "cur";
  gutter.appendChild(line);
}
sheet.prepend(gutter);
const bar = document.createElement("div");
bar.className = "status";
bar.innerHTML = `<span class="file">${sheet.dataset.file}</span><span class="right"><span>© 2026 นายอธิภัทร สุตธรรม</span><span>CC BY 4.0</span></span>`;
sheet.appendChild(bar);
