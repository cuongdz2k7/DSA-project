# Nghiệm thu chương BFS

Ngày kiểm tra: 2026-10-23. Đây là kiểm định HTML/JavaScript trong Chrome offline, không phải chạy Java.

## Kết quả

- Deck có 51 slide; chương BFS ở 41–51. Nội dung và ID của 40 slide trước được đối chiếu với baseline, chỉ số tổng slide được cập nhật.
- Fixture trả P01/P02, năm đường, sáu người và bảy cạnh evidence. Giữ đường trực tiếp và đường hai cạnh tới P02.
- Slide 42 dùng hai tab có/không có tổ tiên chung; chỉ một graph và output tương ứng hiện cùng lúc. Chuyển bằng chuột hoặc phím mũi tên, đồng bộ với dock; tab không giao dùng Q01–Q10: Q09/Q10 chung cụ ở đời thứ tư, nhưng output ba đời rỗng. Mỗi tab có chuỗi bước riêng; Reset giữ tab hiện tại.
- Slide 48 ghép ba cặp tới cùng tổ tiên: một cặp tới P01 và hai cặp tới P02. Mỗi cặp làm nổi cả tuyến P05 và tuyến P06; output vẫn là năm `RelationshipPath` riêng.
- Hai trace có năm/bốn đường; queue lớn nhất của fixture là ba. Map chỉ ghi khi poll; đường hai cạnh được ghi trước khi dừng mở rộng.
- Cạnh P02→P05 đi vòng ngoài; kiểm tra lấy mẫu cả bảy đường SVG không phát hiện cạnh xuyên qua node không liên quan.
- Kiểm tra Next/Previous phục hồi cùng snapshot; Reset, đổi nguồn, Pause giữa chuyển động, autoplay tới kết quả và rời slide hủy hiệu ứng đều đạt. Map không chạy lại entry animation sau mỗi bước.
- Sinh lại bằng author-consolidated, author-dfs, author-kahn, author-bfs và build giữ 51 slide, cho cùng hash HTML.

- Màu nguồn xanh lam/hồng đồng bộ giữa node, cây, map/queue, thẻ và graph, kể cả ALL. Cạnh chung dùng hai lớp nét trên một hình học và một mũi tên.
- Đối chứng bốn đời tìm đúng Q01/Q02 và bốn đường ba cạnh; hàng cụ luôn ở ngoài evidence ba đời.

## Các lệnh đã chạy

Đợt cập nhật tab/đời thứ tư/màu nguồn chạy lại `verify-bfs.cjs` và `verify-motion-coverage.cjs`, đồng thời đối chiếu tái sinh deck/manifest bằng hash. Các bộ còn lại dưới đây là kết quả hồi quy trước đợt cập nhật này.

| Bộ kiểm định | Kết quả |
| --- | --- |
| `verify-bfs.cjs` | 23 nhóm kiểm tra; 98 ảnh; không lỗi layout, JavaScript, request ngoài hoặc asset thiếu; kiểm tra ba cặp đường bằng chứng |
| `verify-motion-coverage.cjs` | 51 slide; không thiếu node/cạnh/thẻ được yêu cầu có motion |
| `verify-math-static.cjs` | 103 công thức ban đầu; 301 trạng thái; đạt kiểm tra KaTeX và bảng tĩnh |
| `verify-consolidated.cjs` | 189 kiểm tra; không lỗi layout |
| `verify-kahn.cjs` | 48 kiểm tra; 40 sự kiện trace; 68 ảnh |
| `verify-topo-dp.cjs` | 9 nhóm kiểm tra; 28 ảnh |
| `verify.cjs` | 114 kiểm tra; 55 trạng thái tương tác; 59 ảnh |

Ảnh BFS gồm trạng thái đầu/giữa/cuối tại 1920×1080, 1440×900 và 1366×768. Đã xem trực tiếp divider, input/output hai tab (đủ ba bước của fixture bốn đời), slide giao evidence và slide trace cặp đường (kể cả trạng thái tổng hợp cuối). Các ảnh kiểm tra hình học tự động nằm trong `bfs-renders/`, báo cáo chi tiết ở `bfs-report.json`.

## Giới hạn và ranh giới

Không sửa Java hoặc contract. Guard trả sớm theo cùng giới tính trong Java vẫn tồn tại; mô phỏng trình bày nhánh BFS theo contract. Ghi chú đầy đủ ở `../../docs/bfs-section.md`. Chi phí hash dùng giả định kỳ vọng hằng, độ dài ID bị chặn; cận bảy đường chỉ áp dụng nếu bổ sung giả định tối đa hai cha/mẹ.
