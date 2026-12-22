# Thế giới vật lý

Trang web học vật lý bằng tiếng Việt, chia thành 9 mảng. Mỗi mảng có phần giải thích, công thức chính và một mô phỏng (hình vẽ chuyển động do máy tính tính ra) để tự kéo thanh trượt.

## Các trang

- `index.html`: trang chủ, liệt kê 9 mảng
- `co-hoc-co-dien.html`: cơ học cổ điển (ném xiên; thêm phần Galileo, vạn vật hấp dẫn của Newton, ba định luật Kepler, cơ học Euler, Lagrange, Hamilton)
- `dao-dong-va-song.html`: dao động và sóng (cộng hai sóng)
- `nhiet-dong-luc-hoc.html`: nhiệt động lực học (hộp khí có pít-tông)
- `dien-tu-hoc.html`: điện từ học (điện trường của hai điện tích)
- `quang-hoc.html`: quang học (khúc xạ ánh sáng)
- `thuyet-tuong-doi.html`: thuyết tương đối (đồng hồ chạy chậm, tàu co ngắn)
- `co-hoc-luong-tu.html`: cơ học lượng tử (hạt trong hộp)
- `vat-ly-hat-nhan.html`: hạt nhân (phóng xạ và chu kỳ bán rã)
- `thien-van-hoc.html`: thiên văn học (quỹ đạo elip theo định luật Kepler)

## Thư mục `assets`

- `style.css`: kiểu dáng dùng chung, tự đổi sáng hoặc tối theo thiết bị
- `common.js`: mã dùng chung cho các mô phỏng. Mỗi trang nạp file này rồi chạy mô phỏng riêng của nó, viết ngay trong file HTML của trang đó.
- `audio/galileo.mp3`: bản đọc phần Galileo Galilei trong trang cơ học cổ điển (2 phút 21 giây)
- `video/quan-tinh-galileo.html`: video "Quán tính của Galileo", viết thành một trang HTML vuốt ngang gồm 10 cảnh, có nhạc nền tạo bằng code. Trang cơ học cổ điển nhúng nó trong mục Video của phần Galileo.
- `video/nguyen-ly-tuong-doi-galileo.html`: video "Nguyên lý tương đối của Galileo", cùng dạng trang HTML vuốt ngang, gồm 9 cảnh, cũng nằm trong mục Video của phần Galileo.
- `video/roi-tu-do-galileo.html`: video "Rơi tự do của Galileo", cùng dạng trang HTML vuốt ngang, gồm 9 cảnh, là video thứ ba trong mục Video của phần Galileo.

## Ghi công

Giọng đọc: Piper TTS (phần mềm chuyển chữ thành giọng nói, của Home Assistant, nền tảng nhà thông minh mã nguồn mở), mô hình vi_VN-vais1000-medium, huấn luyện trên bộ dữ liệu [VAIS-1000](https://ieee-dataport.org/documents/vais-1000-vietnamese-speech-synthesis-corpus), giấy phép CC BY 4.0 (cho dùng tự do nhưng phải ghi nguồn). Mô hình phân phối qua [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) (bộ công cụ giọng nói).

## Cách xem

Mở `index.html` bằng trình duyệt là dùng được, không cần cài gì. Phông chữ lấy từ Google Fonts nên cần có mạng, nếu không trang vẫn chạy nhưng dùng phông mặc định.

Muốn có địa chỉ web công khai, bật GitHub Pages (dịch vụ của GitHub đăng trang web tĩnh miễn phí) trong phần Settings của repo (kho mã nguồn), chọn nhánh `main` và thư mục gốc.
