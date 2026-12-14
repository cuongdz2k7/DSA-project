# Section Content Plan — Family Graph Modeling v2

**G1–G4 đã được người dùng phê duyệt** qua yêu cầu dựng hoàn chỉnh mới nhất. Khán giả biết graph cơ bản, chưa khóa thời lượng. Kế thừa Global Narrative Strategy; áp dụng C09/C10. Đây là section đã được chỉ định, không mở nội dung khác.

## Mục tiêu và bài toán

Từ records gia phả, xây dựng mô hình đồ thị có hướng để hỗ trợ gia phả theo yêu cầu và kiểm tra hôn nhân cận huyết theo tiêu chí tổ tiên chung trong phạm vi ba đời của project. Tổ tiên chung/paths là căn cứ, không là mục tiêu nghiệp vụ cuối cùng. Không đồng nhất với kết luận pháp lý/y khoa.

## Mạch lập luận

Motivation → Problem Statement → Input/Output → nối quan hệ gián tiếp → graph/định nghĩa → hai ứng dụng → cycle/DAG/tree → model/storage → children/parents → bộ nhớ. Mỗi bước giải quyết câu hỏi do bước trước để lại. Không giới thiệu ID/graph trước nhu cầu.

## Kiến thức và phạm vi

Giữ sáu người A–F và năm cạnh A→C,B→C,A→D,B→D,C→E, F không có quan hệ. A/C MALE,B/D FEMALE,E/F UNKNOWN. Chỉ phản ví dụ giả định có E→A. Query E tổ tiên3đời cho E,C,A,B và ba cạnh; query E/D có A/B và bốn path. Đây là minh họa contract, không output chạy Java. Ba đời tính cả source, tối đa2cạnh. Không đưa thuật toán query chi tiết, tỷ lệ di truyền hay pháp luật vào section.

Định nghĩa, quy tắc và lý do cốt lõi hiện diện trên slide. Đối chiếu tĩnh FamilyGraph lưu lists, FamilyTreeBuilder dựng maps chứa edge objects; bảng ID là biểu diễn giải thích. Nhánh implementation lọc gender được ghi nhận riêng trong QA, không sửa code hoặc biến thành định nghĩa quan hệ.

## Gate và nguồn

Architecture mới nhất là nguồn slide; Storyboard chỉ hướng dẫn visual. Người dùng ủy quyền Specs → Build → Render → QA không dừng trung gian; coverage trước build phải PASS. Nguồn: cuộc trò chuyện G1–G4/C10 đã phê duyệt, model-contract.md, FamilyGraph.java, FamilyTreeBuilder.java, Princeton Directed Graphs/Digraph API. Không dùng Plan9slide cũ hoặc 24reveal v1 làm architecture mới.
