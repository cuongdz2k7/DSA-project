# FamilyGraph — Bài toán và mô hình hóa đồ thị gia phả

## Mở presentation

Mở index.html bằng Chrome hoặc Edge. Deck dùng HTML/CSS/JS, font và KaTeX cục bộ; không cần server hay Internet.

- ← / →, Space, PageUp / PageDown: chuyển slide.
- Home / End: về đầu hoặc cuối.
- O: mục lục; N: ghi chú; S: cửa sổ presenter; F: toàn màn hình.
- Các nút, slider và node có thể focus hỗ trợ bàn phím. Khi đang focus range, phím mũi tên thay đổi số đời.
- Mở bằng ID ổn định: index.html?slide=fg-adjacency. Route số của runtime vẫn dùng #/10.

## Mạch nội dung và nguồn chỉnh sửa

Mỗi slide nằm trong một file HTML độc lập ở slides/. Thứ tự nằm trong slides-manifest.json. Chỉnh file tương ứng rồi chạy lệnh sau từ thư mục gia-pha:

    node build.cjs

Không sửa trực tiếp index.html nếu muốn giữ thay đổi qua lần build sau. shell.html quản lý khung chung, navigation và asset references. family-data.js là nguồn duy nhất cho người, cạnh và vị trí đồ thị. presentation.js giữ một SVG ổn định và cập nhật trạng thái; motion.js điều khiển chuỗi chuyển động; styles/familygraph.css ánh xạ theme và định nghĩa component của project.

| # | ID / file trong slides/ | Nội dung |
|---|---|---|
| 01 | fg-motivation.html | Nhu cầu quản lý và truy vấn gia phả |
| 02 | fg-multihop.html | Ghép quan hệ trực tiếp thành đường nhiều đời |
| 03 | fg-input.html | Người, quan hệ và một truy vấn |
| 04 | fg-family-query.html | Phạm vi gia phả: target, k và hướng |
| 05 | fg-common-query.html | Quy ước ba đời và phần giao tổ tiên |
| 06 | fg-model.html | Chuyển người thành đỉnh, quan hệ thành cạnh |
| 07 | fg-direction.html | Ý nghĩa chiều cạnh và truy cập ngược |
| 08 | fg-dag.html | Vì sao chu trình có hướng không hợp lệ |
| 09 | fg-not-tree.html | Hai phụ huynh, node dùng chung, DAG khác cây |
| 10 | fg-adjacency.html | children[p] và các cạnh đi ra |
| 11 | fg-reverse-adjacency.html | parents[c] và các cạnh đi vào |
| 12 | fg-memory.html | Đếm chi phí O(V + E) của chỉ mục |
| 13 | fg-ready.html | Chuyển tiếp sang phần thuật toán |

## Bộ dữ liệu và các giới hạn chuyên môn

- Tám người và tám cạnh đều là dữ liệu giả lập. Tên không quyết định liên kết; ID mới là định danh. Giới tính UNKNOWN không bị suy đoán.
- Cạnh gốc luôn cha/mẹ → con; không mô hình hóa hôn nhân. Thiếu phụ huynh vẫn hợp lệ.
- k đời tính cả target; mỗi hướng lấy tối đa k − 1 cạnh. BOTH không tự lấy anh chị em hoặc vợ/chồng.
- Ba đời của project gồm bản thân, cha/mẹ, ông/bà: đi ngược tối đa hai cạnh từ mỗi người. Tập xét có chứa chính người nguồn.
- Trong ví dụ, P06 và P07 chung P01, P02, với bốn đường bằng chứng. Helper giữ mọi đường trong giới hạn; test bổ sung chứng minh cả đường dài hơn đường ngắn nhất được giữ.
- Nếu có nhiều level, vị trí hiển thị chọn level có trị tuyệt đối lớn nhất, giữ một node và mọi nhãn/cạnh. Fixture chính không có người mang nhiều độ lệch; quy tắc này được kiểm tra bằng fixture nhỏ riêng trong QA, không đưa thêm dataset vào slide.
- Cạnh thử P08 → P01 là phản ví dụ tạm thời của UI. Nó không sửa graph gốc.
- SVG giữ tọa độ ổn định giữa các trạng thái. Node ngoài phạm vi vẫn được làm nhạt để đối chiếu; chúng không thuộc kết quả truy vấn. Tooltip chứa ID, tên và giới tính.
- Đây là mô phỏng JavaScript phục vụ giải thích quy ước, không gọi hoặc xác nhận hành vi các module Java.
- O(V + E) chỉ nói về bảng đỉnh/chỉ mục kề với số trường và tham chiếu cố định. Nếu tính nội dung chuỗi tùy độ dài, cộng tổng độ dài chuỗi; không gộp chi phí liệt kê mọi đường của truy vấn vào con số này.

## Điều khiển minh họa và chuyển động

- ▶ Phát minh họa: chạy chuỗi theo nội dung slide đang xem. Với mô hình hóa, từng bản ghi tạo node/cạnh; với tổ tiên chung, lần lượt xét hai tập rồi lấy giao.
- ■ Dừng minh họa: dừng lượt phát hiện tại; bấm Phát để chạy lại chuỗi.
- ↺ Bắt đầu lại: về trạng thái đầu và phát lại hiệu ứng vào phần nội dung.
- Hiện đầy đủ: tới kết quả cuối của minh họa và hủy hiệu ứng còn sót.
- Các nút và slider trong slide vẫn dùng được khi phát tự động; thao tác thủ công dừng lượt phát đó.
- Điểm sáng thể hiện hướng truy cập. Mũi tên của quan hệ luôn từ cha/mẹ tới con.
- Bản ghi bay là nhãn đối chiếu tạm thời, không phải node/người bổ sung vào dữ liệu.
- Rời slide sẽ hủy chuỗi đang phát. prefers-reduced-motion tắt chuyển động nhưng vẫn cho phép chọn và hiển thị mọi trạng thái.

Mô hình hóa mặc định bắt đầu ở bước người → đỉnh, phạm vi gia phả ở k=1, và tổ tiên chung ở tập của P06. Có thể dùng Hiện đầy đủ để xem ngay trạng thái cuối.

## Kiểm định và ảnh render

    node qa/verify.cjs
    node qa/verify-motion.cjs

QA cần Node.js, Playwright và Chromium. Trên máy hiện tại script có fallback tới Playwright của bundled runtime và Chrome đã cài. Ở máy khác, cài Playwright và đặt CHROME_PATH nếu vị trí Chrome khác.

Kết quả: qa/report.json cho nội dung/chức năng và qa/motion-report.json cho chuyển động bình thường, phát lại, dừng, hủy khi chuyển slide và chế độ giảm chuyển động. Ảnh từng slide và trạng thái: qa/renders/. Checklist gồm dữ liệu, tất cả đường trong phạm vi, số đời, không nhân bản node, graph/list nhất quán, vị trí ổn định, bàn phím, notes/presenter, canvas 1920×1080 và fit 1366×768/1440×900, offline và chế độ giảm chuyển động. Hình ảnh được kiểm tra trực quan thêm sau kiểm tra tự động. Chưa thử trên máy chiếu vật lý.

## Template và giấy phép

Deck được tùy biến từ scaffold xhs-white-editorial đã có; theme rainbow-gradient và các animation/runtime/base CSS của html-ppt được giữ trong assets/. File skill gốc không bị sửa. Lớp project nằm trong styles/.

Bản template gốc được giữ nguyên ở template-original.html, dùng style.css ban đầu và đường dẫn skill trong workspace. README cũ được giữ ở README.template-original.md. Hai bản này là dự phòng của workspace, không thuộc gói phát hành offline.

KaTeX 0.16.22 (MIT) và Inter 5.2.5 qua Fontsource (SIL OFL) nằm trong vendor/ kèm giấy phép. Công thức dùng các lệnh cơ bản từ https://katex.org/docs/supported.html và đã render bằng chính bản KaTeX được đóng gói.

Nguồn học thuật đối chiếu: [Sedgewick & Wayne — Digraph.java](https://github.com/kevin-wayne/algs4/blob/master/src/main/java/edu/princeton/cs/algs4/Digraph.java) cho biểu diễn adjacency list và chi phí Θ(V + E); [DirectedCycle.java](https://github.com/kevin-wayne/algs4/blob/master/src/main/java/edu/princeton/cs/algs4/DirectedCycle.java) cho chu trình có hướng. Quy ước ba đời và phạm vi gia phả là quy ước riêng của project.

Bản nâng cấp motion: xem qa/MOTION.md, qa/motion-report.json và GIF qa/motion-preview.gif. Nguồn trước vòng nâng cấp ở backups/before-motion/.

Presenter CURRENT được đồng bộ cả trạng thái lựa chọn và các bước minh họa của màn hình chính.

Gói ZIP giữ source đang hoạt động, script QA, báo cáo và GIF preview. Ảnh render cùng các bản dự phòng nằm trong workspace nguồn; chạy QA để tạo lại ảnh trong bản đã giải nén.
