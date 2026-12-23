"""Tạo bản đọc (wav) cho mục Galileo bằng Piper, giọng vais1000.

Cách dùng (xem thêm README.md, mục "Bản đọc mp3"):
    python3 -I tools/make_audio.py <thư mục mô hình>/vi_VN-vais1000-medium.onnx out.wav
    ffmpeg -i out.wav -ac 1 -codec:a libmp3lame -b:a 64k assets/audio/galileo.mp3

Danh sách PARTS bên dưới là bản NÓI, khác bản chữ trên trang:
công thức, số liệu và tên riêng được viết thành chữ để giọng đọc phát âm đúng.
"""
import io, sys, wave
from piper import PiperVoice

MODEL = sys.argv[1]
OUT = sys.argv[2]

# Bản đọc: công thức, số liệu và tên riêng được viết thành chữ để giọng đọc phát âm đúng.
# Mỗi phần tử là một đoạn; "---" là chỗ nghỉ dài giữa các phần.
PARTS = [
    "Ga-li-lê-ô Ga-li-lê, nhà vật lý và thiên văn người Ý, sống từ năm một nghìn năm trăm sáu mươi tư đến năm một nghìn sáu trăm bốn mươi hai.",
    "Ga-li-lê đưa thí nghiệm vào trung tâm của vật lý. Trước ông, người ta tin A-ri-xtốt, triết gia Hy Lạp cổ, sống ở thế kỷ bốn trước Công nguyên, và chỉ suy luận. Ga-li-lê đo đạc rồi mới kết luận. Hai ý tưởng của ông là nền móng cho Niu-tơn.",
    "---",
    "Phần thứ nhất: nguyên lý quán tính.",
    "A-ri-xtốt cho rằng muốn vật tiếp tục chuyển động thì phải có lực đẩy liên tục. Ga-li-lê thả viên bi lăn xuống một mặt phẳng nghiêng, rồi cho nó lăn lên mặt phẳng nghiêng thứ hai đặt đối diện. Bi lên gần đúng độ cao ban đầu. Làm mặt thứ hai thoải dần thì bi phải lăn xa hơn mới lên tới độ cao đó. Nếu mặt thứ hai nằm ngang và nhẵn hoàn toàn, bi sẽ lăn mãi không dừng.",
    "Kết luận: vật không chịu lực nào, hoặc chịu các lực cân bằng nhau, thì giữ nguyên vận tốc. Nghĩa là đứng yên, hoặc chuyển động thẳng đều. Trong đời sống, vật dừng lại vì có ma sát, tức là lực cản sinh ra khi hai bề mặt trượt lên nhau, chứ không phải vì nó tự muốn dừng. Niu-tơn sau này đưa kết luận ấy thành định luật thứ nhất của mình.",
    "Ga-li-lê còn nêu nguyên lý tương đối. Trong cabin tàu chạy êm và thẳng đều, thả vật hay tung bóng vẫn cho kết quả y như khi tàu đứng yên, nên bên trong không dùng thí nghiệm cơ học để biết tàu có đang chạy hay không. Nói gọn, định luật cơ học giống nhau trong mọi hệ quy chiếu chuyển động thẳng đều. Hệ quy chiếu là vật mốc dùng để đo chuyển động. Anh-xtanh về sau mở rộng ý này cho cả ánh sáng.",
    "---",
    "Phần thứ hai: nguyên lý rơi tự do.",
    "A-ri-xtốt cho rằng vật nặng rơi nhanh hơn vật nhẹ. Ga-li-lê chỉ ra điều đó sai nếu bỏ qua sức cản của không khí. Tương truyền ông thả vật từ tháp nghiêng Pi-da, thành phố ở Ý. Nhưng chắc chắn hơn là các thí nghiệm bi lăn trên mặt phẳng nghiêng, dùng để làm chậm chuyển động lại cho đo được.",
    "Mọi vật rơi với cùng một gia tốc, ký hiệu là giê, dù nặng hay nhẹ. Vận tốc tăng đều theo thời gian, còn quãng đường tỉ lệ với bình phương thời gian. Giây thứ nhất rơi được một phần, hai giây rơi được bốn phần, ba giây rơi được chín phần.",
    "Năm một nghìn chín trăm bảy mươi mốt, phi hành gia của tàu A-pô-lô mười lăm, chuyến bay của Mỹ lên Mặt Trăng, thả cùng lúc một cái búa và một chiếc lông chim ở nơi gần như không có không khí. Cả hai chạm đất cùng một lúc.",
    "Ga-li-lê cũng chỉ ra chuyển động ném là tổng của hai chuyển động độc lập. Theo phương ngang thì đều, theo phương đứng thì rơi tự do. Vì vậy quỹ đạo là pa-ra-bôn, một đường cong hình chữ U úp, đúng như mô phỏng ở phía trên.",
    "Về công thức. Vận tốc vê bằng giê nhân tê. Quãng đường ét bằng một phần hai nhân giê nhân tê bình phương. Trong đó tê là thời gian rơi tính bằng giây, và giê trên Trái Đất khoảng chín phẩy tám mốt mét trên giây bình phương. Ví dụ rơi ba giây thì quãng đường là một nửa nhân chín phẩy tám mốt nhân chín, được khoảng bốn mươi bốn phẩy một mét.",
]

voice = PiperVoice.load(MODEL)
SHORT, LONG = 0.55, 1.3

def synth(text):
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        voice.synthesize_wav(text, w)
    buf.seek(0)
    with wave.open(buf, "rb") as r:
        return r.getparams(), r.readframes(r.getnframes())

chunks, params = [], None
pending_gap = 0.0
for p in PARTS:
    if p == "---":
        pending_gap = LONG
        continue
    prm, frames = synth(p)
    if params is None:
        params = prm
    if chunks:
        gap = pending_gap or SHORT
        n = int(params.framerate * gap) * params.sampwidth * params.nchannels
        chunks.append(b"\x00" * n)
    pending_gap = 0.0
    chunks.append(frames)

with wave.open(OUT, "wb") as w:
    w.setnchannels(params.nchannels)
    w.setsampwidth(params.sampwidth)
    w.setframerate(params.framerate)
    w.writeframes(b"".join(chunks))
dur = sum(len(c) for c in chunks) / (params.framerate * params.sampwidth * params.nchannels)
print("rate", params.framerate, "duration %.1f s" % dur)
