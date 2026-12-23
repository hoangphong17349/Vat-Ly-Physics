# Thế giới vật lý

Trang web học vật lý bằng tiếng Việt, chia thành 9 mảng. Mỗi mảng có phần giải thích, công thức chính và một mô phỏng (hình vẽ chuyển động do máy tính tính ra) để tự kéo thanh trượt. Riêng trang cơ học cổ điển còn có phần lịch sử từ Galileo đến Hamilton, bản đọc mp3 (file âm thanh nén) và ba video.

Repo (kho mã nguồn) này là nguồn chính thức của dự án. Bản đầu tiên đăng trên claude.ai dưới dạng một file duy nhất đã lỗi thời, đừng dùng làm gốc.

## Đọc phần này trước nếu bạn là cuộc trò chuyện mới

Phần này tóm tắt ngữ cảnh để làm việc tiếp mà không cần hỏi lại.

Quy ước của người dùng (áp dụng cho cả nội dung trang lẫn câu trả lời):

- Viết bằng tiếng Việt.
- Giải thích mọi thuật ngữ và từ tiếng Anh ngay khi nó xuất hiện, theo dạng: từ (giải thích). Không bỏ qua chỗ nào, kể cả trong README này.
- Không kẻ bảng. Dùng đoạn văn hoặc danh sách gạch đầu dòng.

Cách làm việc đã chốt:

- Người dùng nhờ gì thì làm đúng việc đó. Khi người dùng nói "file ổn rồi, không cần sửa" thì chỉ đổi cấu trúc, không sửa nội dung.
- Mỗi thay đổi: sửa file, kiểm tra trong trình duyệt thử (xem mục Kiểm tra), rồi commit (lưu thay đổi vào lịch sử dự án) và đẩy lên `main` (nhánh chính của repo). Lời nhắn commit viết bằng tiếng Việt.
- Trả lời ngắn gọn: nói đã làm gì, đã kiểm tra gì, và nói rõ chỗ nào chưa thử được (ví dụ chưa nghe được âm thanh, chưa vuốt thử trên điện thoại thật).

Điều chưa được xác minh:

- Nội dung vật lý do Claude viết từ kiến thức sẵn có, chưa đối chiếu lại với sách hay nguồn nào. Cần kiểm tra thêm nếu dùng để giảng dạy.
- Giọng đọc mp3 chưa ai nghe lại để kiểm tra phát âm. Nếu người dùng báo đọc sai chỗ nào, sửa chữ trong `tools/make_audio.py` rồi tạo lại file.
- Chưa biết GitHub Pages (dịch vụ của GitHub đăng trang web tĩnh miễn phí) đã được bật hay chưa.

## Các trang

Chín mảng, mỗi mảng một file HTML (ngôn ngữ dựng cấu trúc trang web) riêng, cùng `index.html` làm trang chủ:

- `index.html`: trang chủ, có 9 thẻ dẫn tới từng mảng
- `co-hoc-co-dien.html`: cơ học cổ điển (mô phỏng ném xiên). Trang dài nhất, xem mục riêng bên dưới.
- `dao-dong-va-song.html`: dao động và sóng (cộng hai sóng)
- `nhiet-dong-luc-hoc.html`: nhiệt động lực học (hộp khí có pít-tông)
- `dien-tu-hoc.html`: điện từ học (điện trường của hai điện tích)
- `quang-hoc.html`: quang học (khúc xạ ánh sáng, phản xạ toàn phần)
- `thuyet-tuong-doi.html`: thuyết tương đối (đồng hồ chạy chậm, tàu co ngắn)
- `co-hoc-luong-tu.html`: cơ học lượng tử (hạt trong hộp, nút đo vị trí)
- `vat-ly-hat-nhan.html`: vật lý hạt nhân (400 hạt nhân phóng xạ, chu kỳ bán rã)
- `thien-van-hoc.html`: thiên văn học (quỹ đạo elip theo định luật Kepler)

Ghi chú về cách chia: dao động và sóng thường được xếp là một chủ đề trong cơ học, không phải một nhánh riêng theo cách chia phổ biến. Người dùng đã biết điều này và chọn giữ nguyên thành một trang riêng.

Trang cơ học cổ điển ngoài mô phỏng còn có:

- Phần lịch sử `#lich-su` với tiêu đề "Từ Galileo đến Hamilton", gồm 6 khối: Galileo, Newton (vạn vật hấp dẫn), ba định luật Kepler, Euler, Lagrange, Hamilton. Không có mô phỏng riêng.
- Trong khối Galileo: trình phát bản đọc mp3 (nằm ở cột trái, đứng yên khi cuộn trên máy tính) và mục Video.
- Mục Video có ba video: quán tính, nguyên lý tương đối, rơi tự do.

## Cấu trúc thư mục

- `assets/style.css`: kiểu dáng dùng chung cho mọi trang
- `assets/common.js`: bộ máy mô phỏng dùng chung (xem mục Mô phỏng)
- `assets/audio/galileo.mp3`: bản đọc phần Galileo, 2 phút 21 giây, 1,1 MB
- `assets/video/*.html`: ba video, mỗi video là một trang HTML riêng (xem mục Video)
- `tools/make_audio.py`: script (đoạn mã chạy được) tạo bản đọc (xem mục Bản đọc mp3)

Không có bước build (bước biên dịch hay đóng gói). Không dùng thư viện ngoài. Chỉ có HTML, CSS (ngôn ngữ tạo kiểu cho trang) và JavaScript (ngôn ngữ lập trình chạy trong trình duyệt) thuần. Phông chữ lấy từ Google Fonts (kho phông chữ miễn phí của Google): Bricolage Grotesque (tiêu đề), IBM Plex Sans (chữ thường), IBM Plex Mono (số liệu, nhãn).

## Khung của một trang nhánh

Mỗi trang nhánh (trừ phần lịch sử của cơ học cổ điển) có cùng khung:

- Thanh `nav` (thanh điều hướng) dính trên đầu, có chip (nút nhỏ hình viên thuốc) dẫn tới trang chủ và 9 mảng. Chip của trang hiện tại có `aria-current="page"` (thuộc tính đánh dấu mục đang mở, dành cho trình đọc màn hình).
- Một `section.band` có `id` riêng. Trong đó: `header.sh` gồm nhãn thời kỳ (`.era`), tiêu đề `h2` và đoạn dẫn `.lede`. Rồi `.cols` chia hai cột.
- Cột trái `.txt`: mục "Ý chính" (danh sách `ul`) và mục "Công thức" (mỗi công thức là một `.fx` gồm khối `code` và đoạn giải thích từng ký hiệu).
- Cột phải `figure.lab`: tiêu đề `.cap`, `canvas` (vùng vẽ trong trang web), các thanh điều khiển `.ctls`, nút `.row`, và dòng kết quả `.read`.
- Chân trang có `.pager` (thanh chuyển trang) với nút "Mảng trước" và "Mảng sau".

Muốn thêm mảng mới: sao chép một trang nhánh, đổi nội dung, thêm chip vào thanh `nav` của cả 9 trang cũ, và thêm thẻ vào `index.html`.

## Mô phỏng

Mã dùng chung nằm trong `assets/common.js` và được đưa ra qua `window.Phys` (`makeSim`, `arrow`, `nf`, `rad`, `deg`, `clamp`, `TAU`, `MONO`). Mỗi trang nạp file này, rồi chạy mô phỏng riêng của nó trong thẻ `script` (thẻ chứa đoạn mã JavaScript) ở cuối file HTML của trang đó. Mỗi trang có đúng một lời gọi `makeSim`, id dạng `s-co-hoc`, `s-song`, `s-nhiet`, `s-dien`, `s-quang`, `s-tuong-doi`, `s-luong-tu`, `s-hat-nhan`, `s-thien-van`.

`makeSim(id, tùy chọn)` nhận các hàm tùy chọn:

- `draw(ctx, w, h, v, C, s)`: vẽ một khung hình. `v` là giá trị các thanh trượt, `C` là bảng màu lấy từ biến CSS, `s.t` là thời gian mô phỏng.
- `info(v, s)`: trả về HTML cho dòng kết quả `.read`.
- `step(dt)`: cập nhật trạng thái theo thời gian (chỉ cần khi có chuyển động thật).
- `animated`: có tự chạy hay không. `onchange`, `act`, `onresize`: phản ứng khi kéo thanh trượt, khi bấm nút `data-act`, khi đổi kích thước.

Thanh điều khiển khai báo bằng thuộc tính `data-` trên thẻ `input` hoặc `select`: `data-k` là tên biến trong `v`, `data-unit` là đơn vị hiển thị, `data-dec` là số chữ số thập phân, `data-sign` là hiện dấu cộng. Ô `output` có `data-for` trỏ tới id của thanh trượt. Nút phát và dừng có thuộc tính `data-play`.

Hành vi đã có sẵn: chỉ vẽ khi canvas đang hiện trên màn hình (dùng IntersectionObserver, bộ theo dõi phần tử nhìn thấy được), tôn trọng `prefers-reduced-motion` (cài đặt của người dùng muốn giảm chuyển động, khi đó mô phỏng không tự chạy), đổi màu theo chế độ sáng hoặc tối.

## Giao diện

- Màu và phông được đặt thành token (biến CSS có tên) ở đầu `assets/style.css`: `--bg`, `--bg2`, `--fg`, `--mute`, `--line`, `--lab`, `--accent`, `--accent2`, `--accent3`, `--display`, `--body`, `--mono`.
- Chế độ tối có hai đường vào: theo cài đặt hệ thống (`prefers-color-scheme`) và đặt tay bằng `data-theme="dark"` hoặc `"light"` trên thẻ gốc.
- Chừa lề hai bên tối thiểu 16 px, cộng thêm vùng an toàn của điện thoại (`env(safe-area-inset-*)`, khoảng chừa cho tai thỏ và thanh hệ thống).

Lỗi đã gặp hai lần, tránh lặp lại: khi một khung lưới (`display:grid`) chứa khối công thức dài không xuống dòng (`white-space:nowrap`), cột lưới tự phình rộng làm cả trang tràn ngang trên điện thoại. Cách sửa là luôn đặt `grid-template-columns:minmax(0,1fr)` cho lưới một cột, và `min-width:0` cho phần tử con chứa chữ hoặc mã. Đã áp dụng cho `.person .body`, `.person ul`, `.reader`, `.videos`, `.video-cap`.

## Bản đọc mp3 (mục Galileo)

Trình phát nằm trong khối Galileo của `co-hoc-co-dien.html` (id `reader-galileo`). Có nút phát, tạm dừng, nghe tiếp, nghe lại và thanh tua. Bên dưới có dòng ghi công bắt buộc.

Bản đọc là bản nói, không giống hệt bản chữ: công thức và số liệu viết thành chữ, tên riêng đọc kiểu Việt hóa (Ga-li-lê, Niu-tơn, A-ri-xtốt, Anh-xtanh, Pi-da, A-pô-lô). Toàn bộ chữ đọc nằm trong danh sách `PARTS` của `tools/make_audio.py`. Chuỗi `"---"` trong danh sách là chỗ nghỉ dài giữa các phần.

Cách tạo lại (chạy trên máy Linux, hệ điều hành mã nguồn mở, có mạng tới pip và GitHub):

1. Cài Piper (phần mềm đọc giọng nói mã nguồn mở) bằng pip (công cụ cài thư viện Python): `pip install --break-system-packages piper-tts`
2. Tải mô hình giọng nữ vais1000 từ GitHub bằng curl (công cụ tải file qua dòng lệnh), rồi giải nén bằng tar (công cụ gói và giải nén file): `curl -SL -o m.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-vi_VN-vais1000-medium.tar.bz2` và `tar xjf m.tar.bz2`
3. Tạo file wav (định dạng âm thanh không nén): `python3 -I tools/make_audio.py <thư mục mô hình>/vi_VN-vais1000-medium.onnx out.wav`
4. Đổi sang mp3 bằng ffmpeg (công cụ xử lý âm thanh và video), mono (một kênh âm thanh), 64 kbps (kilô-bít mỗi giây, mức nén cho file nhẹ): `ffmpeg -i out.wav -ac 1 -codec:a libmp3lame -b:a 64k assets/audio/galileo.mp3`
5. Nếu độ dài đổi, sửa chuỗi `2:21` trong trình phát (có hai chỗ: thẻ `reader-time` và đoạn script).

Lưu ý khi tạo:

- Không tải mô hình từ Hugging Face (kho mô hình AI), vì bị chặn trong môi trường đám mây (lỗi 403).
- Không dùng sherpa-onnx bản 2.0.4 để đọc: nó báo lỗi không chuyển chữ thành âm vị (đơn vị âm thanh) với mô hình này. Dùng Piper trực tiếp.
- Cảnh báo "piper đã đổi tên thành piper_tts" chỉ là cảnh báo, vẫn chạy bình thường.
- Chỉ có một giọng (nữ), chưa đổi được giọng khác.

## Video

Ba video trong `assets/video/` là các trang HTML dựng sẵn theo kiểu video vuốt ngang (từng cảnh một, tỉ lệ 9:16, có nhạc nền tạo bằng code, không phải file video thật). Do người dùng gửi vào, giữ nguyên, không sửa bên trong:

- `quan-tinh-galileo.html`: "Quán tính của Galileo", 10 cảnh. Là video duy nhất có thao tác giữ ngón tay để tạm dừng và phím cách.
- `nguyen-ly-tuong-doi-galileo.html`: "Nguyên lý tương đối của Galileo", 9 cảnh.
- `roi-tu-do-galileo.html`: "Rơi tự do của Galileo", 9 cảnh.

Cách nhúng trong `co-hoc-co-dien.html`: mỗi video là một khối `figure.video` trong `.videos`, có khung `.video-frame` mang `data-src` và nút "Xem video". Chỉ khi bấm, script mới tạo `iframe` (khung nhúng một trang web trong trang khác). Bấm "Đóng video" thì gỡ iframe, nên nhạc dừng theo. Mở video nào thì các video khác tự đóng, để nhạc nền không chồng lên nhau. Mỗi khối còn có nút "Mở ở tab mới" (thẻ trình duyệt mới) để xem toàn màn hình, nhất là trên điện thoại.

Lý do chỉ tải khi bấm: trên điện thoại, video chặn thao tác cuộn trang khi ngón tay chạm vào nó, nên không để tự hiện sẵn.

Muốn thêm video mới: chép file vào `assets/video/` (tên viết thường, nối bằng dấu gạch), thêm một khối `figure.video` mới (sao chép khối có sẵn, đổi `id`, `data-src`, tiêu đề, mô tả, đường dẫn nút "Mở ở tab mới"), và thêm một dòng vào mục này.

## Ghi công

Giọng đọc: Piper TTS (phần mềm chuyển chữ thành giọng nói, của Home Assistant, nền tảng nhà thông minh mã nguồn mở), mô hình vi_VN-vais1000-medium, huấn luyện trên bộ dữ liệu [VAIS-1000](https://ieee-dataport.org/documents/vais-1000-vietnamese-speech-synthesis-corpus), giấy phép CC BY 4.0 (cho dùng tự do nhưng phải ghi nguồn). Mô hình phân phối qua [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) (bộ công cụ giọng nói).

Dòng ghi công này phải luôn hiện dưới trình phát bản đọc trong trang cơ học cổ điển. Nếu thêm bản đọc cho trang khác, thêm cùng dòng đó.

## Kiểm tra

Cách đã dùng cho mọi thay đổi, bằng Playwright (công cụ điều khiển trình duyệt tự động, chạy không hiện cửa sổ) với Chromium (trình duyệt mã nguồn mở, nền tảng của Chrome):

- Kiểm tra cú pháp JavaScript trong mọi thẻ `script` (dùng `new Function` trong Node, môi trường chạy JavaScript ngoài trình duyệt).
- Mở trang, bấm thử nút và thanh trượt, đọc trạng thái trả về.
- Với video: bấm "Xem video", bấm nút bắt đầu bên trong, chuyển cảnh bằng phím mũi tên, rồi đóng. Kiểm tra mở video này thì video kia tự đóng.
- Với trình phát mp3: bấm phát, dừng, tua, đọc nhãn nút và thời gian.
- Đặt khung nhìn rộng 390 px và 360 px (cỡ điện thoại), kiểm tra `document.documentElement.scrollWidth > innerWidth` phải là sai (không tràn ngang).
- Môi trường đám mây không tới được Google Fonts, nên ảnh chụp thấy phông dự phòng. Trên máy người dùng phông vẫn tải bình thường.

Chưa kiểm tra được trong môi trường đám mây: vuốt bằng ngón tay trên điện thoại thật, và nghe âm thanh (nhạc nền video, giọng đọc).

## Git (công cụ quản lý lịch sử thay đổi của mã nguồn)

- Repo: `hoangphong17349/Vat-Ly-Physics` trên GitHub, nhánh `main`. Địa chỉ để clone (tải cả repo về máy), viết đúng chữ thường: `https://github.com/hoangphong17349/vat-ly-physics`.
- Đẩy lên (push): `git -c push.negotiate=true push origin main`.
- Lời nhắn commit viết bằng tiếng Việt, dòng đầu nêu việc đã làm, các dòng sau liệt kê chi tiết.

## Cách xem

Mở `index.html` bằng trình duyệt là dùng được, không cần cài gì. Phông chữ lấy từ Google Fonts nên cần có mạng, nếu không trang vẫn chạy nhưng dùng phông mặc định.

Muốn có địa chỉ web công khai, bật GitHub Pages trong phần Settings của repo, chọn nhánh `main` và thư mục gốc.

## Việc có thể làm tiếp

Đây là gợi ý, chưa ai yêu cầu:

- Các trang nhánh ngoài cơ học cổ điển còn ngắn (khoảng 6 đến 8 KB, một mô phỏng mỗi trang). Có thể thêm phần lịch sử nhân vật, bản đọc mp3 và video cho từng trang, theo mẫu của cơ học cổ điển.
- Bản đọc cho các khối Newton, Kepler, Euler, Lagrange, Hamilton.
- Video cho ba định luật Newton và ba định luật Kepler.
