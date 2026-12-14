/* Editable educational DFS content. */
module.exports={
  "dfs-three-states": {
    tag: "DFS · THUẬT TOÁN BẰNG LỜI",
    title: 'DFS phát hiện chu trình qua <span class="xw-grad">một cạnh quay lại đường đang duyệt</span>',
    html: `<div class="df-state-cards" aria-label="Ba trạng thái DFS">
      <article><b>UNVISITED</b><p>DFS chưa khám phá đỉnh này.</p></article>
      <article><b>VISITING</b><p>Đỉnh đang nằm trên đường duyệt hiện tại.</p></article>
      <article><b>VISITED</b><p>DFS đã xét hết các cạnh đi ra và rời đỉnh này.</p></article>
    </div>
    <div class="df-words-grid">
      <div>
        <div class="kx-kicker">TRÌNH TỰ DUYỆT</div>
        <ol class="df-steps">
          <li class="df-step"><span aria-hidden="true">01</span><div><h3>Khởi tạo</h3><p>Mọi đỉnh bắt đầu ở trạng thái <code>UNVISITED</code>. Stack lưu đường DFS hiện tại. Bảng <code>pos</code> lưu vị trí của mỗi đỉnh trên stack.</p></div></li>
          <li class="df-step"><span aria-hidden="true">02</span><div><h3>Chọn điểm bắt đầu</h3><p>Xét lần lượt mọi đỉnh và gọi DFS từ mỗi đỉnh còn <code>UNVISITED</code>. Nhờ vậy, ta xét được cả những đỉnh mà lượt duyệt trước chưa tới.</p></div></li>
          <li class="df-step"><span aria-hidden="true">03</span><div><h3>Đi vào một đỉnh</h3><p>Khi gọi <code>DFS(u)</code>, đánh dấu <code>u</code> là <code>VISITING</code>, đưa <code>u</code> vào stack và ghi vị trí. Xét lần lượt từng cạnh <span data-math="u \\to v"></span> theo ba trường hợp bên phải.</p></div></li>
          <li class="df-step"><span aria-hidden="true">04</span><div><h3>Quay lui khi hết cạnh</h3><p>Nếu chưa tìm thấy chu trình, lấy <code>u</code> khỏi stack, xóa vị trí và đánh dấu <code>u</code> là <code>VISITED</code>.</p></div></li>
        </ol>
        <p class="df-source-note">Trong Java, stack là <code>activePath</code> và bảng vị trí <code>pos</code> là <code>activeIndexes</code>.</p>
      </div>
      <aside class="df-branches">
        <div class="kx-kicker">XỬ LÝ CẠNH <span data-math="u \\to v"></span></div>
        <article class="df-branch-card"><b><code>UNVISITED</code> · Đi sâu</b><p>Gọi <code>DFS(v)</code>. Nếu nhánh này tìm thấy chu trình, trả ngay kết quả đó.</p></article>
        <article class="df-branch-card"><b><code>VISITING</code> · Khép vòng</b><p>Stack đã chứa đường từ <code>v</code> đến <code>u</code>. Cạnh <span data-math="u \\to v"></span> khép vòng. Lấy đoạn từ <code>pos[v]</code> đến cuối stack, rồi thêm <code>v</code> vào cuối.</p></article>
        <article class="df-branch-card"><b><code>VISITED</code> · Xét cạnh tiếp theo</b><p>Các nhánh từ <code>v</code> đã được kiểm tra. Tiếp tục xét cạnh đi ra tiếp theo của <code>u</code>.</p></article>
      </aside>
    </div>
    <div class="df-outcomes" aria-label="Hai kết quả của DFS">
      <div><b>Tìm thấy chu trình</b><p>Trả danh sách đỉnh theo thứ tự của vòng, với đỉnh đầu lặp lại ở cuối.</p></div>
      <div><b>Duyệt hết đồ thị</b><p>Trả danh sách rỗng và kết luận đồ thị là DAG.</p></div>
    </div>`
  },
  "dfs-cycle-witness": {
    "tag": "DFS · KHÔI PHỤC MỘT CHU TRÌNH",
    "title": "Lấy đúng đoạn khép vòng, <span class=\"xw-grad\">giữ A ở ngoài chu trình.</span>",
    "html": "\n<p class=\"kx-lead\">Tại cạnh G → D, activePath = [A, D, F, G]. D đang VISITING và activeIndexes[D] = 1: chu trình bắt đầu ở D.</p>\n<div class=\"df-witness-grid\"><div class=\"df-witness-scene\"><div class=\"df-graph\" data-df-witness-graph></div><div class=\"df-stack-caption\">activePath thật · giữ nguyên khi trả chu trình</div><div class=\"df-stack\" data-df-real-stack></div><div class=\"df-stack-caption\">Bản sao để minh họa pop · đáy → đỉnh</div><div class=\"df-stack\" data-df-copy-stack></div></div>\n<aside class=\"df-witness-copy\"><ol class=\"df-steps\"><li class=\"df-step\" data-df-step=\"0\"><span>01</span><div><h3>Dừng ở cạnh quay lại G → D.</h3><p>D có mặt trên đường từ gốc DFS tới G, nên D → F → G → D là một vòng khép kín.</p></div></li><li class=\"df-step\" data-df-step=\"1\"><span>02</span><div><h3>Pop từ bản sao stack tới khi lấy được D.</h3><p>Lần lượt lấy G, F, D. Dừng trước A; A chỉ dẫn vào chu trình, không nằm trong đoạn khép vòng.</p></div></li><li class=\"df-step\" data-df-step=\"2\"><span>03</span><div><h3>Đảo thứ tự và nối lại đỉnh đầu.</h3><p>[G, F, D] → [D, F, G]; thêm D ở cuối để biểu diễn cạnh G → D.</p></div></li></ol><div class=\"df-cycle-result\"><b data-df-tray-title></b><code data-df-witness-output></code></div></aside></div>\n<div class=\"df-note\"><b>Trong source:</b> chép đoạn activePath từ activeIndexes[D] đến cuối, rồi thêm D. Cách pop trên bản sao chỉ minh họa cùng một đoạn; không phá stack đang duyệt.</div>"
  },
  "dfs-complexity": {
    "tag": "DFS · CHỨNG MINH ĐỘ PHỨC TẠP",
    "title": "Mỗi đỉnh khám phá một lần, <span class=\"xw-grad\">mỗi cạnh xét nhiều nhất một lần.</span>",
    "html": "\n<p class=\"kx-lead\"><span data-math=\"V\"></span> là tập đỉnh, <span data-math=\"E\"></span> là tập cạnh; |V| và |E| là số phần tử. <span data-math=\"\\mathcal{O}\"></span> mô tả bậc tăng của chi phí. Phân tích này dùng danh sách kề.</p>\n<div class=\"df-cost-grid\"><table class=\"df-cost-table\"><thead><tr><th>Thao tác</th><th>Chi tiết</th><th>Chi phí</th></tr></thead><tbody>\n<tr data-df-cost=\"0\"><td>Khởi tạo đồ thị</td><td>Khởi tạo |V| mục, thêm |E| cạnh; vòng ngoài xét mỗi ID một lần.</td><td>O(|V| + |E|)</td></tr>\n<tr data-df-cost=\"1\"><td>Khám phá và hoàn tất đỉnh</td><td>Chỉ đệ quy khi UNVISITED. VISITING chặn đi vòng; VISITED chặn duyệt lại phần đã xong.</td><td>O(|V|)</td></tr>\n<tr data-df-cost=\"2\"><td>Xét cạnh đi ra</td><td>Mỗi cạnh kề của đỉnh chỉ được duyệt một lần khi quét DFS; tổng số lần duyệt cạnh tối đa là |E|.</td><td>O(|E|)</td></tr>\n</tbody></table><aside class=\"df-cost-sum\"><div class=\"kx-kicker\">CỘNG CÁC PHẦN VIỆC</div><p>O(|V| + |E|)<br>+ O(|V|)<br>+ O(|E|)</p><b>O(|V| + |E|)</b><p data-df-cost-message></p></aside></div>\n<div class=\"df-memory\"><div><b>O(|V|) cho phần duyệt</b><p>states, activePath, activeIndexes và call stack; mỗi đỉnh có tối đa một vị trí trên đường hiện tại.</p></div><div><b>O(|V| + |E|) nếu tính cả adjacency mới</b><p>Giả định thao tác hash kỳ vọng O(1). Đệ quy sâu tới |V| có thể tràn stack; DFS xét cạnh, không liệt kê mọi đường đi.</p></div></div>"
  }
};
