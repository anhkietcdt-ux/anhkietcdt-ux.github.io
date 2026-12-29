(function(){
const LESSONS = [
{ id:"phat", title:"Đức Phật là ai", sub:"Một con người tìm ra con đường thoát khổ — không phải một vị thần ban phước.",
  body:`
<p>Đức Phật lịch sử là <b>Siddhattha Gotama</b> (Tất-đạt-đa Cồ-đàm), sinh ra trong dòng tộc Sakya ở vùng biên giới Ấn Độ – Nepal ngày nay, khoảng thế kỷ 6–5 trước Công nguyên (niên đại chính xác vẫn còn tranh luận giữa các học giả). Chữ <span class="pali">Buddha</span> không phải tên riêng mà là danh hiệu, nghĩa là <b>"Người đã tỉnh thức"</b>.</p>
<h3>Những mốc chính</h3>
<div class="tbl-wrap"><table>
<tr><th>Sự kiện</th><th>Nơi chốn</th><th>Ý nghĩa</th></tr>
<tr><td>Đản sinh</td><td>Vườn Lumbinī</td><td>Thái tử sống đầy đủ trong cung điện</td></tr>
<tr><td>Xuất gia (29 tuổi)</td><td>Kapilavatthu</td><td>Sau khi thấy già, bệnh, chết và một vị tu sĩ</td></tr>
<tr><td>6 năm khổ hạnh</td><td>Rừng Uruvelā</td><td>Nhận ra ép xác cực đoan không dẫn đến giải thoát</td></tr>
<tr><td>Giác ngộ (35 tuổi)</td><td>Bodh Gaya, dưới cội Bồ-đề</td><td>Tìm ra <b>Trung đạo</b> và chân lý Tứ Diệu Đế</td></tr>
<tr><td>Bài pháp đầu tiên</td><td>Vườn Nai (Sarnath)</td><td>"Chuyển Pháp luân" cho 5 vị đồng tu</td></tr>
<tr><td>Nhập Niết-bàn (80 tuổi)</td><td>Kusinārā</td><td>Sau 45 năm đi khắp nơi giảng dạy</td></tr>
</table></div>
<h3>Trung đạo</h3>
<p>Trải nghiệm quan trọng nhất trước khi giác ngộ: Ngài đã sống cả hai cực — hưởng thụ tột độ trong cung và khổ hạnh tột độ trong rừng — và thấy cả hai đều không đưa đến tuệ giác. Con đường Ngài dạy vì thế được gọi là <b>Trung đạo</b>: không buông thả, không hành hạ bản thân.</p>
<div class="note"><b>Điểm cần nhớ:</b> Đức Phật tự nhận mình là người <i>chỉ đường</i>. Việc đi là của mỗi người. Đạo Phật vì thế đặt trọng tâm vào thực hành và tự quan sát, không phải vào niềm tin mù quáng.</div>`,
  reflect:"Trong đời sống của bạn, đâu là một 'cực đoan' (quá buông thả hoặc quá khắt khe với bản thân) mà Trung đạo có thể giúp cân bằng?",
  quiz:[
   {q:"Chữ 'Buddha' có nghĩa là gì?",o:["Vị thần tối cao","Người đã tỉnh thức","Vị vua của các vua","Người bất tử"],a:1,w:"Buddha là danh hiệu, xuất phát từ gốc từ 'budh' — tỉnh thức, hiểu biết."},
   {q:"Vì sao Ngài từ bỏ lối khổ hạnh?",o:["Vì bị bệnh nặng","Vì vua cha yêu cầu","Vì thấy ép xác cực đoan không dẫn đến tuệ giác","Vì đã giác ngộ xong"],a:2,w:"Chính trải nghiệm này dẫn đến giáo lý Trung đạo."},
   {q:"Bài pháp đầu tiên được giảng ở đâu?",o:["Bodh Gaya","Kusinārā","Lumbinī","Vườn Nai (Sarnath)"],a:3,w:"Tại Vườn Nai, Ngài giảng Tứ Diệu Đế cho 5 vị đồng tu — sự kiện gọi là Chuyển Pháp luân."}
  ]},
{ id:"tambao", title:"Tam Bảo & Quy y", sub:"Ba chỗ nương tựa của người học Phật.",
  body:`
<p><b>Tam Bảo</b> (<span class="pali">Tiratana</span>) là ba ngôi báu mà người Phật tử nương tựa:</p>
<div class="tbl-wrap"><table>
<tr><th>Ngôi báu</th><th>Là gì</th><th>Nương tựa theo nghĩa</th></tr>
<tr><td><b>Phật</b> <span class="pali">Buddha</span></td><td>Bậc giác ngộ</td><td>Tấm gương cho thấy giác ngộ là khả thi — và tiềm năng tỉnh thức trong chính mình</td></tr>
<tr><td><b>Pháp</b> <span class="pali">Dhamma</span></td><td>Giáo lý và chân lý Ngài chỉ ra</td><td>Bản đồ để đi</td></tr>
<tr><td><b>Tăng</b> <span class="pali">Saṅgha</span></td><td>Cộng đồng người tu tập</td><td>Bạn đồng hành, người đi trước</td></tr>
</table></div>
<h3>Quy y nghĩa là gì?</h3>
<p>"Quy y" là <b>trở về nương tựa</b>. Đây không phải là khấn xin một thế lực bên ngoài che chở, mà là quyết định lấy Phật – Pháp – Tăng làm phương hướng sống. Một hình ảnh hay dùng: người đi thuyền giữa sông lớn nương vào chiếc bè — bè không đi thay bạn, nhưng giúp bạn qua sông.</p>
<h3>Pháp có sáu đặc tính</h3>
<p>Kinh điển mô tả Pháp là: được khéo giảng; <b>thiết thực hiện tại</b>; không bị thời gian chi phối; <b>đến để thấy</b> (<span class="pali">ehipassiko</span> — mời đến kiểm chứng); có khả năng dẫn dắt hướng thượng; và người trí có thể tự mình chứng biết.</p>
<div class="note"><b>Ehipassiko</b> là tinh thần cốt lõi khi học Phật: đừng tin chỉ vì kinh sách nói, vì thầy nói hay vì truyền thống — hãy tự quan sát và kiểm chứng trong đời sống.</div>`,
  reflect:"Nếu 'Tăng' theo nghĩa rộng là những người cùng đi đường tu tập, thì trong đời bạn ai (hoặc nhóm nào) đang đóng vai trò đó?",
  quiz:[
   {q:"Tam Bảo gồm những gì?",o:["Phật, Pháp, Tăng","Giới, Định, Tuệ","Tham, Sân, Si","Từ, Bi, Hỷ"],a:0,w:"Giới–Định–Tuệ là Tam học; Tham–Sân–Si là Tam độc."},
   {q:"'Quy y' hiểu đúng nhất là:",o:["Xin thần linh ban phước","Trở về nương tựa, lấy Tam Bảo làm hướng sống","Bắt buộc phải xuất gia","Thề không bao giờ phạm lỗi"],a:1,w:"Quy y là một lựa chọn định hướng, không phải hợp đồng xin–cho."},
   {q:"'Ehipassiko' nghĩa là:",o:["Hãy tin tuyệt đối","Hãy đến để thấy, tự kiểm chứng","Hãy cúng dường","Hãy giữ im lặng"],a:1,w:"Pháp mời người học tự mình quan sát và kiểm chứng."}
  ]},
{ id:"tudieude", title:"Tứ Diệu Đế", sub:"Bốn sự thật cao quý — xương sống của toàn bộ giáo lý.",
  body:`
<p>Bài pháp đầu tiên ở Vườn Nai trình bày Bốn Sự Thật (<span class="pali">Cattāri Ariyasaccāni</span>). Cách dễ nhớ nhất là mô hình của một người thầy thuốc:</p>
<div class="tbl-wrap"><table>
<tr><th>Sự thật</th><th>Tương ứng y khoa</th><th>Việc cần làm</th></tr>
<tr><td><b>1. Khổ</b> <span class="pali">Dukkha</span></td><td>Chẩn đoán bệnh</td><td>Cần <b>hiểu rõ</b></td></tr>
<tr><td><b>2. Tập</b> <span class="pali">Samudaya</span></td><td>Tìm nguyên nhân</td><td>Cần <b>buông bỏ</b></td></tr>
<tr><td><b>3. Diệt</b> <span class="pali">Nirodha</span></td><td>Tiên lượng: có thể khỏi</td><td>Cần <b>chứng nghiệm</b></td></tr>
<tr><td><b>4. Đạo</b> <span class="pali">Magga</span></td><td>Phác đồ điều trị</td><td>Cần <b>thực hành</b></td></tr>
</table></div>
<h3>1. Khổ — không chỉ là đau đớn</h3>
<p><span class="pali">Dukkha</span> rộng hơn chữ "khổ" trong tiếng Việt: là sự bất toại nguyện, chông chênh, không trọn vẹn. Kinh liệt kê: sinh, già, bệnh, chết; gần người mình ghét; xa người mình thương; mong mà không được; và nói gọn lại — sự bám chấp vào năm uẩn là khổ.</p>
<p>Đây <b>không phải cái nhìn bi quan</b>. Bác sĩ nói bạn bị bệnh không phải là bi quan — đó là bước đầu để chữa.</p>
<h3>2. Tập — nguồn gốc là khát ái</h3>
<p>Nguyên nhân của khổ là <span class="pali">taṇhā</span> — khát ái, sự thèm muốn không ngừng. Có ba dạng: khát ái dục lạc; khát ái được tồn tại, được trở thành; và khát ái không tồn tại, muốn chối bỏ.</p>
<h3>3. Diệt — khổ có thể chấm dứt</h3>
<p>Khi khát ái được buông xuống hoàn toàn, khổ chấm dứt. Trạng thái đó gọi là <b>Niết-bàn</b> (<span class="pali">Nibbāna</span>) — nghĩa gốc là "dập tắt", như ngọn lửa tắt khi hết nhiên liệu.</p>
<h3>4. Đạo — con đường tám nhánh</h3>
<p>Phương pháp cụ thể là <b>Bát Chánh Đạo</b>, được học chi tiết ở bài tiếp theo.</p>`,
  reflect:"Chọn một chuyện khiến bạn phiền lòng gần đây. Thử phân tích theo Tứ Diệu Đế: khổ ở đây là gì? Khát ái nằm ở đâu? Nếu buông được thì sẽ thế nào?",
  quiz:[
   {q:"Theo Tứ Diệu Đế, nguyên nhân của khổ là:",o:["Số phận","Thần linh trừng phạt","Khát ái (taṇhā)","Xã hội bất công"],a:2,w:"Sự thật thứ hai — Tập đế — chỉ ra khát ái là gốc rễ."},
   {q:"Việc cần làm với Khổ đế là:",o:["Trốn tránh","Hiểu rõ","Chứng nghiệm","Tiêu diệt ngay"],a:1,w:"Khổ cần hiểu, Tập cần buông, Diệt cần chứng, Đạo cần tu."},
   {q:"Nghĩa gốc của 'Nibbāna' là:",o:["Thiên đường","Dập tắt (ngọn lửa)","Tái sinh","Hư vô"],a:1,w:"Niết-bàn là sự dập tắt lửa tham–sân–si, không phải một cõi trời hay sự hư vô."}
  ]},
{ id:"batchanh", title:"Bát Chánh Đạo", sub:"Tám nhánh của một con đường — tu cùng lúc, không phải tám bậc thang.",
  body:`
<p>Bát Chánh Đạo (<span class="pali">Ariya Aṭṭhaṅgika Magga</span>) gồm tám yếu tố, gom thành <b>Tam học</b>: Giới – Định – Tuệ. Chữ "chánh" (<span class="pali">sammā</span>) nghĩa là đúng đắn, trọn vẹn, hài hòa.</p>
<div class="tbl-wrap"><table>
<tr><th>Nhóm</th><th>Yếu tố</th><th>Trong đời thường</th></tr>
<tr><td rowspan="2"><b>Tuệ</b><br><span class="pali">paññā</span></td><td>Chánh kiến</td><td>Hiểu đúng về Tứ Diệu Đế, về nhân–quả</td></tr>
<tr><td>Chánh tư duy</td><td>Ý hướng buông xả, không sân hận, không làm hại</td></tr>
<tr><td rowspan="3"><b>Giới</b><br><span class="pali">sīla</span></td><td>Chánh ngữ</td><td>Không nói dối, nói đâm thọc, nói thô ác, nói vô ích</td></tr>
<tr><td>Chánh nghiệp</td><td>Hành động không sát hại, không trộm cắp, không tà hạnh</td></tr>
<tr><td>Chánh mạng</td><td>Kiếm sống bằng nghề không gây hại</td></tr>
<tr><td rowspan="3"><b>Định</b><br><span class="pali">samādhi</span></td><td>Chánh tinh tấn</td><td>Nỗ lực ngăn điều xấu, nuôi điều tốt</td></tr>
<tr><td>Chánh niệm</td><td>Biết rõ thân, cảm thọ, tâm, pháp trong hiện tại</td></tr>
<tr><td>Chánh định</td><td>Tâm an trú, tập trung, không tán loạn</td></tr>
</table></div>
<h3>Vì sao là "con đường" chứ không phải "bậc thang"?</h3>
<p>Tám yếu tố nâng đỡ lẫn nhau như tám nan hoa của một bánh xe — đó cũng là lý do bánh xe Pháp thường có tám nan. Giữ giới giúp tâm bớt xao động → dễ định; tâm định → thấy rõ → tuệ sâu hơn; tuệ sâu hơn → giữ giới tự nhiên hơn. Một vòng xoắn đi lên.</p>
<div class="note"><b>Bắt đầu từ đâu?</b> Với người mới, Chánh ngữ là cửa vào thực tế nhất: một ngày thử quan sát lời mình nói — có thật không, có ích không, có đúng lúc không.</div>`,
  reflect:"Trong tám yếu tố, yếu tố nào bạn thấy mình đang làm tốt nhất, và yếu tố nào khó nhất? Vì sao?",
  quiz:[
   {q:"Chánh ngữ, Chánh nghiệp, Chánh mạng thuộc nhóm nào?",o:["Tuệ","Định","Giới","Không thuộc nhóm nào"],a:2,w:"Ba yếu tố liên quan hành vi và lời nói thuộc Giới."},
   {q:"Chánh niệm thuộc nhóm:",o:["Giới","Định","Tuệ","Tín"],a:1,w:"Chánh tinh tấn, Chánh niệm, Chánh định thuộc nhóm Định."},
   {q:"Tám yếu tố được tu tập như thế nào?",o:["Xong bước 1 mới sang bước 2","Chỉ cần chọn một yếu tố","Cùng lúc, hỗ trợ lẫn nhau","Chỉ người xuất gia mới tu được"],a:2,w:"Như tám nan hoa của cùng một bánh xe."}
  ]},
{ id:"phapan", title:"Tam Pháp Ấn & Ngũ Uẩn", sub:"Ba dấu ấn của mọi hiện tượng — và 'cái tôi' được cấu thành thế nào.",
  body:`
<p>Tam pháp ấn (<span class="pali">tilakkhaṇa</span>) là ba đặc tính mà mọi pháp hữu vi đều mang:</p>
<div class="tbl-wrap"><table>
<tr><th>Đặc tính</th><th>Pali</th><th>Ý nghĩa</th></tr>
<tr><td><b>Vô thường</b></td><td class="pali">anicca</td><td>Mọi thứ đều sinh–diệt, thay đổi từng khoảnh khắc</td></tr>
<tr><td><b>Khổ</b></td><td class="pali">dukkha</td><td>Cái vô thường thì không thể làm chỗ dựa bền vững</td></tr>
<tr><td><b>Vô ngã</b></td><td class="pali">anattā</td><td>Không có một cái "tôi" cố định, độc lập, làm chủ</td></tr>
</table></div>
<p style="font-size:14.5px;color:var(--muted)">Ghi chú: truyền thống Đại thừa thường trình bày ba pháp ấn là Vô thường – Vô ngã – Niết-bàn tịch tịnh. Hai cách nói không mâu thuẫn, chỉ khác điểm nhấn.</p>
<h3>Ngũ uẩn — "cái tôi" gồm những gì?</h3>
<p>Khi nhìn kỹ, cái mà ta gọi là "tôi" chỉ là năm nhóm hiện tượng (<span class="pali">khandha</span>) vận hành cùng nhau:</p>
<ol>
<li><b>Sắc</b> <span class="pali">rūpa</span> — thân thể, vật chất</li>
<li><b>Thọ</b> <span class="pali">vedanā</span> — cảm giác dễ chịu, khó chịu, trung tính</li>
<li><b>Tưởng</b> <span class="pali">saññā</span> — nhận biết, gán nhãn ("đây là màu đỏ")</li>
<li><b>Hành</b> <span class="pali">saṅkhāra</span> — ý muốn, thói quen, phản ứng tâm lý</li>
<li><b>Thức</b> <span class="pali">viññāṇa</span> — sự hay biết</li>
</ol>
<p>Ví dụ kinh điển: "cỗ xe" không nằm ở bánh, ở trục hay ở thùng xe — nó là tên gọi cho sự kết hợp của các bộ phận. "Tôi" cũng vậy.</p>
<div class="note"><b>Vô ngã ≠ không có gì.</b> Vô ngã không phủ nhận bạn đang tồn tại, suy nghĩ, chịu trách nhiệm. Nó phủ nhận một <i>cái lõi bất biến</i> đứng đằng sau. Hiểu điều này làm nhẹ đi rất nhiều sự tự ái, so sánh và sợ hãi.</div>`,
  reflect:"Nhớ lại một lần bạn giận. Thử tách cơn giận đó ra thành năm uẩn: cảm giác trên thân? cảm thọ? nhận thức/gán nhãn? phản ứng? Cơn giận có còn là 'tôi' nữa không?",
  quiz:[
   {q:"Tam pháp ấn (theo cách trình bày phổ biến) gồm:",o:["Vô thường, Khổ, Vô ngã","Phật, Pháp, Tăng","Giới, Định, Tuệ","Tham, Sân, Si"],a:0,w:"Đây là ba đặc tính của mọi pháp hữu vi."},
   {q:"Uẩn nào là 'cảm giác dễ chịu, khó chịu, trung tính'?",o:["Sắc","Thọ","Tưởng","Thức"],a:1,w:"Thọ (vedanā) là cảm thọ."},
   {q:"'Vô ngã' có nghĩa là:",o:["Con người không tồn tại","Không cần chịu trách nhiệm","Không có cái 'tôi' cố định, độc lập","Phải từ bỏ bản thân"],a:2,w:"Vô ngã phủ nhận một cái lõi bất biến, không phủ nhận sự hiện hữu hay trách nhiệm."}
  ]},
{ id:"nghiep", title:"Nghiệp & Luân hồi", sub:"Nghiệp là hành động có chủ ý — không phải số phận an bài.",
  body:`
<p><span class="pali">Kamma</span> (nghiệp) nghĩa đen là "hành động". Đức Phật định nghĩa rõ: <b>tác ý</b> (<span class="pali">cetanā</span>) chính là nghiệp. Nghĩa là điều quyết định không chỉ là việc làm bề ngoài mà là ý định đằng sau nó.</p>
<h3>Ba cửa tạo nghiệp</h3>
<ul><li><b>Thân</b> — việc làm</li><li><b>Khẩu</b> — lời nói</li><li><b>Ý</b> — suy nghĩ, ý định (gốc của hai cửa kia)</li></ul>
<h3>Những hiểu lầm phổ biến</h3>
<div class="tbl-wrap"><table>
<tr><th>Hiểu lầm</th><th>Thực ra</th></tr>
<tr><td>"Nghiệp là số phận, không thay đổi được"</td><td>Nghiệp là hành động <i>đang làm</i>. Hiện tại luôn là lúc tạo nghiệp mới.</td></tr>
<tr><td>"Mọi chuyện xảy ra đều do nghiệp"</td><td>Kinh điển nêu nhiều nhân tố khác (thời tiết, cơ thể, hoàn cảnh…). Đổ hết cho nghiệp là cái nhìn sai.</td></tr>
<tr><td>"Người gặp nạn là đáng bị như vậy"</td><td>Dùng nghiệp để phán xét người khác đi ngược tinh thần từ bi.</td></tr>
</table></div>
<h3>Luân hồi không cần linh hồn</h3>
<p><span class="pali">Saṃsāra</span> là vòng sinh tử tiếp nối. Nhưng vì vô ngã, không có một "linh hồn" nguyên vẹn đi từ đời này sang đời khác. Hình ảnh hay dùng: <b>mồi lửa từ ngọn nến này sang ngọn nến khác</b> — ngọn lửa mới không phải là ngọn cũ, nhưng cũng không hoàn toàn khác, vì nó được châm từ ngọn cũ.</p>
<div class="note"><b>Góc nhìn thực tế:</b> Dù bạn chưa chắc về chuyện kiếp sau, nghiệp vẫn kiểm chứng được ngay trong đời này: mỗi lần nổi giận là một lần "tập" cho cơn giận dễ bùng hơn. Thói quen tâm chính là nghiệp đang vận hành.</div>`,
  reflect:"Một thói quen nhỏ (tốt hoặc xấu) của bạn đã hình thành từ những lựa chọn lặp lại như thế nào? Bạn muốn 'tạo nghiệp' mới gì trong tuần này?",
  quiz:[
   {q:"Đức Phật định nghĩa nghiệp chính là:",o:["Số phận","Tác ý (cetanā)","Kết quả may rủi","Sự trừng phạt"],a:1,w:"Ý định đằng sau hành động là yếu tố cốt lõi của nghiệp."},
   {q:"Câu nào đúng về nghiệp?",o:["Nghiệp đã định sẵn, không đổi được","Mọi việc xảy ra đều do nghiệp","Hiện tại luôn là lúc tạo nghiệp mới","Chỉ hành động bằng thân mới là nghiệp"],a:2,w:"Nghiệp gồm thân–khẩu–ý, và luôn đang được tạo ra."},
   {q:"Hình ảnh minh họa luân hồi mà không có linh hồn cố định:",o:["Nước chảy vào biển","Mồi lửa từ nến này sang nến khác","Con rắn lột da","Mặt trời mọc lặn"],a:1,w:"Ngọn lửa mới không đồng nhất, nhưng cũng không tách rời ngọn cũ."}
  ]},
{ id:"duyenkhoi", title:"Duyên khởi", sub:"Không có gì tự mình tồn tại — mọi thứ nương vào nhau mà sinh.",
  body:`
<p>Duyên khởi (<span class="pali">Paṭicca-samuppāda</span>) được xem là giáo lý sâu nhất. Công thức căn bản rất ngắn:</p>
<div class="quote">Cái này có thì cái kia có. Cái này sinh thì cái kia sinh.<br>Cái này không thì cái kia không. Cái này diệt thì cái kia diệt.<small>Công thức Duyên khởi — tóm lược từ kinh điển</small></div>
<p>Một chén trà có mặt nhờ lá trà, đất, mưa, nắng, người trồng, người hái, nước, lửa… Không có yếu tố nào trong đó là "chén trà", nhưng thiếu chúng thì không có chén trà.</p>
<h3>Mười hai nhân duyên</h3>
<p>Áp dụng vào vòng khổ của con người, kinh điển trình bày chuỗi 12 mắt xích:</p>
<ol class="chain">
<li>Vô minh</li><li>Hành</li><li>Thức</li><li>Danh sắc</li><li>Lục nhập</li><li>Xúc</li><li>Thọ</li><li class="cut">Ái</li><li>Thủ</li><li>Hữu</li><li>Sinh</li><li>Lão tử</li>
</ol>
<p>Điểm mấu chốt cho người thực hành nằm giữa <b>Thọ → Ái</b>. Cảm giác dễ chịu hay khó chịu (thọ) tự nó chưa phải là khổ. Khổ bắt đầu khi ta phản ứng bằng thèm muốn hoặc chống đối (ái). Chánh niệm giúp ta <b>nhận ra khoảng hở</b> giữa hai mắt xích đó — và không để chuỗi tiếp tục chạy tự động.</p>
<div class="note"><b>Ví dụ:</b> Đọc một bình luận khó chịu (xúc) → cảm giác khó chịu (thọ) → muốn phản bác ngay (ái) → bám vào quan điểm "mình đúng" (thủ) → cãi nhau… Nếu nhận ra ở bước thọ, bạn có lựa chọn khác.</div>`,
  reflect:"Lần gần nhất bạn phản ứng 'tự động' là khi nào? Thử viết lại chuỗi xúc → thọ → ái → thủ của lần đó. Bạn có thể dừng ở đâu?",
  quiz:[
   {q:"Nội dung cốt lõi của Duyên khởi là:",o:["Mọi thứ do một đấng tạo ra","Mọi thứ nương vào nhau mà sinh khởi","Mọi thứ ngẫu nhiên","Mọi thứ vĩnh cửu"],a:1,w:"'Cái này có thì cái kia có' — không gì tự mình tồn tại."},
   {q:"Mắt xích đầu tiên trong 12 nhân duyên là:",o:["Ái","Sinh","Vô minh","Xúc"],a:2,w:"Vô minh — không thấy rõ bản chất sự vật — là khởi đầu của chuỗi."},
   {q:"Điểm thực hành quan trọng để 'cắt' vòng khổ nằm giữa:",o:["Sinh và Lão tử","Thọ và Ái","Thức và Danh sắc","Hữu và Sinh"],a:1,w:"Cảm thọ chưa phải là khổ; phản ứng thèm muốn/chống đối mới khởi động phần còn lại."}
  ]},
{ id:"thuchanh", title:"Thực hành hằng ngày", sub:"Ngũ giới, Tứ vô lượng tâm, và năm phút theo dõi hơi thở.",
  body:`
<h3>Ngũ giới — nền đạo đức căn bản</h3>
<p>Năm giới là những <b>cam kết tự nguyện</b>, không phải điều cấm do ai áp đặt. Mỗi giới vừa bảo vệ người khác vừa bảo vệ sự bình an của chính mình.</p>
<div class="tbl-wrap"><table>
<tr><th>Giới</th><th>Mặt tích cực nên nuôi dưỡng</th></tr>
<tr><td>Không sát sinh</td><td>Tôn trọng và bảo vệ sự sống</td></tr>
<tr><td>Không trộm cắp</td><td>Rộng rãi, biết chia sẻ</td></tr>
<tr><td>Không tà dâm</td><td>Chung thủy, trách nhiệm trong các mối quan hệ</td></tr>
<tr><td>Không nói dối</td><td>Nói lời chân thật, có ích</td></tr>
<tr><td>Không dùng chất gây say</td><td>Giữ tâm tỉnh táo, sáng suốt</td></tr>
</table></div>
<h3>Tứ vô lượng tâm</h3>
<ul>
<li><b>Từ</b> <span class="pali">mettā</span> — mong người khác được an vui</li>
<li><b>Bi</b> <span class="pali">karuṇā</span> — mong người khác bớt khổ</li>
<li><b>Hỷ</b> <span class="pali">muditā</span> — vui với niềm vui, thành công của người khác</li>
<li><b>Xả</b> <span class="pali">upekkhā</span> — tâm bình thản, không thiên vị</li>
</ul>
<h3>Niệm hơi thở — bài tập 5 phút</h3>
<ol>
<li>Ngồi thoải mái, lưng thẳng nhưng không gồng.</li>
<li>Để hơi thở tự nhiên — không điều khiển.</li>
<li>Biết rõ: "thở vào, tôi biết mình thở vào; thở ra, tôi biết mình thở ra".</li>
<li>Khi tâm chạy đi (chắc chắn sẽ có), chỉ cần nhận ra và nhẹ nhàng đưa về hơi thở. <b>Nhận ra mình bị xao lãng chính là khoảnh khắc chánh niệm</b> — không phải thất bại.</li>
</ol>
<div class="breath">
  <div class="circle" id="circle"><span id="cue">Sẵn sàng</span></div>
  <div class="timer" id="timer">05:00</div>
  <button class="cpb" id="breathBtn">Bắt đầu 5 phút</button>
</div>
<p style="font-size:14px;color:var(--muted)">Vòng tròn chỉ là gợi ý nhịp (khoảng 4 giây vào, 4 giây ra). Nếu hơi thở tự nhiên của bạn khác nhịp này, cứ theo hơi thở của mình.</p>
<div class="quote">Tránh mọi điều ác, làm các việc lành, giữ tâm ý trong sạch — đó là lời dạy của chư Phật.<small>Tinh thần Kinh Pháp Cú, kệ 183 (diễn ý)</small></div>`,
  reflect:"Chọn một giới và một tâm vô lượng để thực hành có ý thức trong 7 ngày tới. Ghi lại bạn sẽ làm cụ thể điều gì.",
  quiz:[
   {q:"Ngũ giới nên được hiểu là:",o:["Luật cấm có hình phạt","Cam kết tự nguyện bảo vệ mình và người","Chỉ dành cho tu sĩ","Điều kiện để được thần linh che chở"],a:1,w:"Giới là tự nguyện, xuất phát từ hiểu biết và từ bi."},
   {q:"Vui với thành công của người khác là tâm:",o:["Từ","Bi","Hỷ","Xả"],a:2,w:"Hỷ (muditā) — đối trị lòng ganh tị."},
   {q:"Khi ngồi thiền mà tâm chạy đi, nên:",o:["Tự trách mình","Bỏ cuộc","Nhận ra và nhẹ nhàng đưa về hơi thở","Cố gắng ép tâm trống rỗng"],a:2,w:"Khoảnh khắc nhận ra chính là chánh niệm đang có mặt."}
  ]},
{ id:"kalama", part:1, title:"Kinh Kalama: tự mình kiểm chứng", sub:"Trước khi tin một điều gì, kể cả lời Phật dạy, hãy tự mình xem xét.",
  body:`
<p>Dân làng Kesaputta (bộ tộc Kālāma) hỏi Đức Phật: có quá nhiều thầy đến đây, ai cũng khen giáo lý mình và chê người khác, biết tin ai? Câu trả lời của Ngài (Tăng Chi Bộ, AN 3.65) thường được xem là "hiến chương tự do tư tưởng" của đạo Phật.</p>
<h3>Mười điều đừng vội dựa vào</h3>
<div class="tbl-wrap"><table>
<tr><th>Đừng tin chỉ vì…</th><th>Trong đời sống hôm nay</th></tr>
<tr><td>Nghe truyền miệng nhiều lần</td><td>"Ai cũng nói vậy"</td></tr>
<tr><td>Truyền thống lâu đời</td><td>"Xưa giờ vẫn làm thế"</td></tr>
<tr><td>Tin đồn</td><td>Tin chuyển tiếp trên mạng xã hội</td></tr>
<tr><td>Có trong kinh sách</td><td>"Sách ghi vậy mà"</td></tr>
<tr><td>Hợp lý luận</td><td>Lập luận nghe trơn tru</td></tr>
<tr><td>Suy diễn</td><td>"Nếu A thì chắc chắn B"</td></tr>
<tr><td>Vẻ bề ngoài hợp lý</td><td>Trình bày đẹp, số liệu nhiều</td></tr>
<tr><td>Hợp với quan điểm sẵn có</td><td>Thấy đúng ý mình nên tin</td></tr>
<tr><td>Người nói có vẻ đáng tin</td><td>Chức danh, danh tiếng</td></tr>
<tr><td>"Vị ấy là thầy ta"</td><td>Nể người dạy mình</td></tr>
</table></div>
<h3>Vậy dựa vào đâu?</h3>
<p>Khi <b>tự mình biết rõ</b>: điều này là bất thiện, bị người trí chê trách, nếu làm theo sẽ đưa đến tổn hại và khổ đau — thì hãy từ bỏ. Ngược lại, điều gì là thiện, được người trí tán thán, làm theo đem lại lợi ích và an lạc — thì hãy thực hành.</p>
<p>Đức Phật hỏi lại dân làng: khi tham, sân, si khởi lên trong một người, điều đó có lợi hay có hại? Họ tự trả lời được. Tiêu chuẩn kiểm chứng nằm ngay trong kinh nghiệm của mỗi người.</p>
<div class="note"><b>Lưu ý:</b> Kinh Kalama không dạy "nghi ngờ tất cả" hay "tin gì cũng được". Nó dạy <i>kiểm chứng bằng kết quả</i>, có tham khảo ý kiến người trí. Đó cũng là tinh thần của người làm kỹ thuật: giả thuyết phải được thử, không phải được tin.</div>`,
  reflect:"Một niềm tin của bạn mà bạn chưa từng kiểm chứng là gì? Nếu thử xét nó theo tiêu chuẩn Kalama (có lợi hay có hại, người trí khen hay chê), kết quả ra sao?",
  quiz:[
   {q:"Theo Kinh Kalama, tiêu chuẩn cuối cùng để chấp nhận một điều là:",o:["Có ghi trong kinh sách","Do thầy mình dạy","Tự mình thấy rõ nó thiện, có lợi, được người trí tán thán","Được nhiều người tin"],a:2,w:"Kinh dạy kiểm chứng bằng kinh nghiệm và kết quả, có tham khảo người trí."},
   {q:"Kinh Kalama có dạy 'không tin vào bất cứ điều gì' không?",o:["Có, phải nghi ngờ mọi thứ","Không — dạy kiểm chứng rồi thực hành điều thiện","Có, trừ lời Phật","Kinh không nói về niềm tin"],a:1,w:"Nghi ngờ là bước đầu; mục đích là thấy rõ để từ bỏ điều ác, làm điều lành."},
   {q:"'Đừng tin vì người nói có vẻ đáng tin' nhắc ta tránh:",o:["Tôn trọng người khác","Dựa vào uy tín thay cho kiểm chứng","Học hỏi từ chuyên gia","Đặt câu hỏi"],a:1,w:"Uy tín là gợi ý tốt để lắng nghe, nhưng không thay được việc tự xem xét."}
  ]},
{ id:"muiten", part:1, title:"Mũi tên thứ hai", sub:"Khi gặp chuyện khó: nỗi đau thì khó tránh, nhưng phần khổ thêm vào là do mình.",
  body:`
<p>Trong Kinh Mũi Tên (Tương Ưng Bộ, SN 36.6), Đức Phật so sánh: một người bị bắn trúng một mũi tên, rồi ngay sau đó lại bị bắn thêm mũi thứ hai. Người ấy chịu đau hai lần.</p>
<div class="tbl-wrap"><table>
<tr><th></th><th>Mũi tên thứ nhất</th><th>Mũi tên thứ hai</th></tr>
<tr><td><b>Là gì</b></td><td>Cảm thọ khó chịu thật sự: đau, mất mát, thất bại, bị chê</td><td>Phản ứng của tâm: lo âu, tự trách, oán giận, nhai đi nhai lại</td></tr>
<tr><td><b>Tránh được không?</b></td><td>Thường là không</td><td><b>Có thể</b></td></tr>
<tr><td><b>Ví dụ</b></td><td>Máy hỏng giữa ca, khách phàn nàn</td><td>"Sao lúc nào cũng là mình", mất ngủ cả đêm vì nghĩ mãi</td></tr>
</table></div>
<h3>Người không hiểu và người hiểu</h3>
<p>Theo kinh, người chưa học khi gặp cảm thọ khổ thì sầu muộn, than van, rối loạn — chịu cả thọ trên thân lẫn thọ trong tâm. Người đã học vẫn cảm nhận nỗi đau trên thân, nhưng <b>không để tâm bị cuốn theo</b> — chỉ chịu một mũi tên.</p>
<p>Kinh còn chỉ ra một điểm tinh tế: vì không biết cách thoát khổ nào khác, người ta thường chạy tìm dục lạc để quên — và vòng lặp thèm muốn – chán chường lại tiếp tục.</p>
<h3>Ba bước thực tế</h3>
<ol>
<li><b>Gọi tên mũi tên thứ nhất</b>: "Đây là chuyện đã xảy ra." Không thêm bình luận.</li>
<li><b>Nhận ra mũi tên thứ hai đang tới</b>: câu chuyện mình kể thêm, cơn giận, nỗi sợ về tương lai.</li>
<li><b>Quay về việc cần làm</b>: bước tiếp theo cụ thể là gì? Làm bước đó.</li>
</ol>
<div class="note"><b>Không phải dửng dưng.</b> Không bắn mũi tên thứ hai không có nghĩa là không quan tâm. Tâm không rối thì xử lý chuyện thật tốt hơn — như người sửa máy bình tĩnh tìm lỗi nhanh hơn người hoảng hốt.</div>`,
  reflect:"Nhớ lại một chuyện gần đây khiến bạn khó chịu. Đâu là mũi tên thứ nhất, và bạn đã tự bắn thêm những mũi tên nào?",
  quiz:[
   {q:"'Mũi tên thứ hai' tượng trưng cho:",o:["Một tai họa khác ập đến","Phản ứng sầu muộn, oán giận của tâm","Nghiệp của kiếp trước","Lời chê của người khác"],a:1,w:"Mũi thứ nhất là cảm thọ khổ; mũi thứ hai là phản ứng tâm lý mình tự thêm vào."},
   {q:"Người đã học Pháp khi gặp đau đớn trên thân thì:",o:["Không còn cảm thấy đau","Vẫn đau trên thân nhưng tâm không bị cuốn theo","Tìm dục lạc để quên đi","Chịu đau gấp đôi"],a:1,w:"Thân vẫn cảm nhận; khác biệt nằm ở chỗ tâm không thêm khổ."},
   {q:"Không bắn mũi tên thứ hai có nghĩa là:",o:["Mặc kệ mọi chuyện","Giả vờ như không có gì","Thấy rõ sự việc, không thêm khổ, rồi làm việc cần làm","Đổ lỗi cho người khác"],a:2,w:"Đó là sự tỉnh táo, không phải sự thờ ơ."}
  ]},
{ id:"batphong", part:1, title:"Tám ngọn gió đời", sub:"Được – mất, khen – chê: thứ ai cũng gặp, và cách đứng vững giữa chúng.",
  body:`
<p>Đức Phật dạy có tám pháp thế gian (<span class="pali">lokadhamma</span>, Tăng Chi Bộ AN 8.6) luôn xoay vần quanh mỗi người. Người Việt hay gọi là <b>Bát phong</b> — tám ngọn gió.</p>
<div class="tbl-wrap"><table>
<tr><th>Gió thuận</th><th>Gió nghịch</th></tr>
<tr><td>Được <span class="pali">lābha</span></td><td>Mất <span class="pali">alābha</span></td></tr>
<tr><td>Danh tiếng <span class="pali">yasa</span></td><td>Không danh tiếng <span class="pali">ayasa</span></td></tr>
<tr><td>Khen <span class="pali">pasaṃsā</span></td><td>Chê <span class="pali">nindā</span></td></tr>
<tr><td>Vui <span class="pali">sukha</span></td><td>Khổ <span class="pali">dukkha</span></td></tr>
</table></div>
<h3>Điều kinh nhấn mạnh</h3>
<p>Cả người chưa học lẫn người đã học đều gặp tám ngọn gió này — không ai được miễn. Khác nhau ở chỗ: người đã học <b>quán sát rằng chúng vô thường, có rồi mất, luôn biến đổi</b>. Vì vậy được thì không say, mất thì không sụp; khen không làm tâm phồng lên, chê không làm tâm xẹp xuống.</p>
<h3>Vì sao gió thuận cũng nguy hiểm?</h3>
<p>Ta thường chỉ đề phòng gió nghịch. Nhưng lời khen, thăng chức, tiền thưởng cũng làm tâm chao đảo: sinh tự mãn, sợ mất, và khiến lần bị chê sau đau hơn. Ai càng bám vào lời khen thì càng dễ bị lời chê làm tổn thương.</p>
<div class="note"><b>Áp dụng:</b> Khi được khen hay bị chê, thử tự hỏi: "Đây là ngọn gió nào?" Chỉ cần gọi tên, ngọn gió đã bớt sức đẩy. Sau đó hỏi tiếp: "Trong lời này có gì đúng để mình học?" — tiếp nhận nội dung, không ôm cảm xúc.</div>
<div class="quote">Như tảng đá kiên cố không bị gió lay động, người trí không dao động trước khen và chê.<small>Kinh Pháp Cú, kệ 81 (diễn ý)</small></div>`,
  reflect:"Trong tám ngọn gió, ngọn nào thổi bạn chao đảo nhiều nhất? Lần gần nhất nó thổi tới, bạn đã phản ứng thế nào?",
  quiz:[
   {q:"Tám pháp thế gian gồm bốn cặp:",o:["Sinh–tử, già–trẻ, giàu–nghèo, khỏe–bệnh","Được–mất, danh–vô danh, khen–chê, vui–khổ","Tham–sân, si–mạn, nghi–kiến, ái–thủ","Thân–khẩu, ý–nghiệp, giới–định, tuệ–xả"],a:1,w:"Đó là bốn cặp gió thuận và gió nghịch trong AN 8.6."},
   {q:"Theo kinh, người đã học Pháp khác người chưa học ở chỗ:",o:["Không bao giờ gặp gió nghịch","Chỉ gặp gió thuận","Thấy rõ chúng vô thường nên tâm không bị cuốn theo","Tránh xa xã hội"],a:2,w:"Ai cũng gặp tám pháp này; khác nhau ở cách nhìn và phản ứng."},
   {q:"Vì sao gió thuận (khen, được) cũng cần cẩn thận?",o:["Vì nó là nghiệp xấu","Vì bám vào nó sinh tự mãn và sợ mất","Vì không được phép vui","Vì nó không có thật"],a:1,w:"Bám vào lời khen làm ta dễ tổn thương hơn khi bị chê."}
  ]},
{ id:"loinoi", part:1, title:"Nói lời chân chánh", sub:"Năm câu hỏi trước khi nói — trong gia đình, với đồng nghiệp, trên mạng.",
  body:`
<p>Chánh ngữ không chỉ là "đừng nói dối". Kinh điển (Tăng Chi Bộ AN 5.198; Trung Bộ MN 21) nêu năm đặc điểm của lời nói khéo:</p>
<div class="tbl-wrap"><table>
<tr><th>Tiêu chí</th><th>Câu hỏi tự kiểm</th></tr>
<tr><td><b>1. Đúng thời</b> <span class="pali">kālena</span></td><td>Bây giờ có phải lúc thích hợp để nói không?</td></tr>
<tr><td><b>2. Đúng sự thật</b> <span class="pali">sacca</span></td><td>Mình đã kiểm tra chưa, hay chỉ đoán?</td></tr>
<tr><td><b>3. Nhẹ nhàng</b> <span class="pali">saṇha</span></td><td>Có cách nói nào dịu hơn mà vẫn đủ ý?</td></tr>
<tr><td><b>4. Có lợi ích</b> <span class="pali">attha</span></td><td>Nói ra giúp được gì cho ai?</td></tr>
<tr><td><b>5. Với tâm từ</b> <span class="pali">mettacitta</span></td><td>Mình đang nói vì muốn giúp hay vì muốn thắng?</td></tr>
</table></div>
<h3>Khi sự thật khó nghe</h3>
<p>Kinh Vương tử Vô Úy (Trung Bộ, MN 58) cho thấy cách Đức Phật chọn lời: Ngài không nói điều sai hay vô ích; với điều đúng và có ích nhưng người nghe không thích, Ngài vẫn nói — nhưng <b>biết chọn đúng thời điểm</b>. Ngài ví như người cha thấy con nhỏ ngậm hòn sỏi trong miệng: dù con khóc, vẫn phải móc ra, vì thương.</p>
<h3>Bốn lỗi của lời nói</h3>
<ul>
<li><b>Nói dối</b> — kể cả "nói dối vô hại" vì ngại.</li>
<li><b>Nói hai lưỡi</b> — đem chuyện bên này kể bên kia để chia rẽ.</li>
<li><b>Nói thô ác</b> — mắng nhiếc, mỉa mai, hạ nhục.</li>
<li><b>Nói vô ích</b> — tán gẫu, thêu dệt, nói chuyện người vắng mặt.</li>
</ul>
<div class="note"><b>Áp dụng khi góp ý công việc:</b> nói về sự việc, không nói về con người ("bản báo cáo thiếu số liệu ca đêm", không phải "anh làm ẩu"); chọn lúc riêng, không trước đám đông; kèm đề xuất cách sửa. Đủ cả năm tiêu chí.</div>`,
  reflect:"Hôm nay, trước khi gửi một tin nhắn hay email quan trọng, hãy đọc lại một lần với năm câu hỏi. Bạn sẽ sửa gì?",
  quiz:[
   {q:"Tiêu chí nào KHÔNG nằm trong năm đặc điểm của lời nói khéo?",o:["Đúng thời","Đúng sự thật","Làm người nghe hài lòng","Với tâm từ"],a:2,w:"Lời đúng và có ích đôi khi khó nghe; điều quan trọng là đúng thời và với tâm từ."},
   {q:"Với một sự thật có ích nhưng khó nghe, Đức Phật:",o:["Không bao giờ nói","Nói ngay bất kể hoàn cảnh","Nói, nhưng chọn đúng thời điểm","Nhờ người khác nói"],a:2,w:"Theo MN 58, Ngài biết thời để nói những điều như vậy."},
   {q:"Đem chuyện người này kể cho người kia để gây chia rẽ là:",o:["Nói dối","Nói hai lưỡi","Nói vô ích","Chánh ngữ"],a:1,w:"Nói hai lưỡi (lưỡng thiệt) là một trong bốn lỗi của lời nói."}
  ]},
{ id:"sanhan", part:1, title:"Chuyển hóa sân hận", sub:"Năm cách gỡ cơn giận và mối hận theo lời Đức Phật.",
  body:`
<div class="quote">Hận thù không bao giờ dập tắt được hận thù. Chỉ có không hận thù mới dập tắt được hận thù — đó là quy luật muôn đời.<small>Kinh Pháp Cú, kệ 5 (diễn ý)</small></div>
<p>Sân (<span class="pali">dosa</span>) là một trong ba gốc rễ bất thiện. Cơn giận đốt người giận trước tiên: tim đập nhanh, ngủ không yên, nói điều sau này hối tiếc.</p>
<h3>Năm cách gỡ bỏ hiềm hận (Tăng Chi Bộ, AN 5.161)</h3>
<div class="tbl-wrap"><table>
<tr><th>Cách</th><th>Làm cụ thể</th></tr>
<tr><td><b>1. Tu tâm từ</b></td><td>Mong người ấy được bình an — dù chỉ thử nghĩ trong một phút</td></tr>
<tr><td><b>2. Tu tâm bi</b></td><td>Thấy người ấy cũng đang khổ, đang bị cơn giận của họ hành hạ</td></tr>
<tr><td><b>3. Tu tâm xả</b></td><td>Bình thản, không để chuyện của họ chiếm hết tâm mình</td></tr>
<tr><td><b>4. Không để tâm tới</b></td><td>Chủ động không nhai lại chuyện cũ; chuyển sự chú ý sang việc khác</td></tr>
<tr><td><b>5. Quán nghiệp</b></td><td>"Người ấy là chủ nhân của hành động mình, sẽ nhận kết quả của nó" — mình không cần làm thay việc trả đũa</td></tr>
</table></div>
<h3>Ví dụ cái cưa</h3>
<p>Trong Kinh Ví Dụ Cái Cưa (Trung Bộ, MN 21), Đức Phật dùng một hình ảnh cực đoan có chủ ý: dù bị kẻ cướp dùng cưa cắt từng phần thân thể, ai khởi tâm sân với chúng thì chưa làm theo lời Ngài dạy. Mục đích không phải để ta chịu đựng bạo lực, mà để thấy rõ: <b>không có lý do nào đủ lớn để nuôi lòng thù hận</b> — vì người chịu hại trước tiên là chính mình.</p>
<div class="note"><b>Tha thứ ≠ chấp nhận sai.</b> Buông hận không có nghĩa là để người khác tiếp tục làm hại mình. Bạn vẫn có thể nói rõ, đặt ranh giới, báo cáo sự việc — nhưng làm với tâm sáng suốt thay vì tâm muốn trả thù.</div>`,
  reflect:"Có ai mà bạn vẫn còn khó chịu khi nghĩ đến? Trong năm cách trên, cách nào bạn thấy có thể thử với người đó ngay tuần này?",
  quiz:[
   {q:"Theo Kinh Pháp Cú, điều gì dập tắt được hận thù?",o:["Trả đũa cho công bằng","Không hận thù","Thời gian","Lãng quên"],a:1,w:"Kệ 5: chỉ có không hận thù mới dập tắt được hận thù."},
   {q:"'Không để tâm tới' trong AN 5.161 nghĩa là:",o:["Giả vờ không biết","Chủ động thôi nhai lại chuyện cũ, chuyển sự chú ý","Cắt đứt mọi quan hệ","Nén cơn giận xuống"],a:1,w:"Không nuôi dưỡng ý nghĩ về chuyện đó là một cách tháo gỡ."},
   {q:"Buông bỏ hận thù có nghĩa là phải:",o:["Để người khác tiếp tục làm hại mình","Im lặng chịu đựng mọi chuyện","Hành động sáng suốt, có thể đặt ranh giới, nhưng không mang tâm trả thù","Coi như chuyện chưa từng xảy ra"],a:2,w:"Tha thứ và bảo vệ bản thân không mâu thuẫn nhau."}
  ]},
{ id:"trienca", part:1, title:"Năm chướng ngại của tâm", sub:"Vì sao khó tập trung khi làm việc, học hành — và cách gỡ từng thứ.",
  body:`
<p>Ngũ triền cái (<span class="pali">pañca nīvaraṇa</span>) là năm thứ "che lấp" tâm, làm tâm không thấy rõ. Trong Tương Ưng Bộ (SN 46.55), Đức Phật dùng hình ảnh <b>chậu nước soi mặt</b>: nước trong và yên thì soi rõ mặt; nước bị làm đục theo năm cách thì không thấy gì.</p>
<div class="tbl-wrap"><table>
<tr><th>Chướng ngại</th><th>Chậu nước</th><th>Khi làm việc</th><th>Đối trị</th></tr>
<tr><td><b>Tham dục</b> <span class="pali">kāmacchanda</span></td><td>Nước pha màu</td><td>Muốn lướt điện thoại, nghĩ chuyện ăn chơi</td><td>Thấy rõ cái lợi ngắn, cái hại dài; để điện thoại xa</td></tr>
<tr><td><b>Sân</b> <span class="pali">byāpāda</span></td><td>Nước đun sôi</td><td>Bực đồng nghiệp, khó chịu với việc</td><td>Tâm từ; tách sự việc khỏi con người</td></tr>
<tr><td><b>Hôn trầm, thụy miên</b> <span class="pali">thīna-middha</span></td><td>Nước phủ rêu</td><td>Uể oải, buồn ngủ, trì hoãn</td><td>Đứng dậy, ra ánh sáng, đi bộ; ngủ đủ</td></tr>
<tr><td><b>Trạo cử, hối quá</b> <span class="pali">uddhacca-kukkucca</span></td><td>Nước gợn sóng vì gió</td><td>Bồn chồn, nhảy việc liên tục, áy náy chuyện cũ</td><td>Theo dõi hơi thở; làm từng việc một</td></tr>
<tr><td><b>Nghi</b> <span class="pali">vicikicchā</span></td><td>Nước đục để trong bóng tối</td><td>Lưỡng lự mãi không bắt tay vào làm</td><td>Hỏi người hiểu biết; làm thử một bước nhỏ</td></tr>
</table></div>
<h3>Bước đầu tiên luôn là nhận ra</h3>
<p>Trong Kinh Niệm Xứ, việc đầu tiên không phải là đuổi chướng ngại đi, mà là <b>biết rõ</b>: "Trong tôi đang có buồn ngủ" — "Trong tôi đang có bực bội". Chỉ riêng việc gọi đúng tên đã làm chướng ngại yếu đi, vì ta không còn bị nó điều khiển mà không biết.</p>
<div class="note"><b>Áp dụng:</b> Khi ngồi vào bàn mà không làm được gì, đừng chỉ trách mình lười. Hỏi: "Nước đang bị làm đục kiểu nào?" Mỗi loại cần một cách xử lý khác — uể oải cần vận động, bồn chồn cần dừng lại thở, lưỡng lự cần làm thử một bước nhỏ.</div>`,
  reflect:"Trong năm chướng ngại, cái nào ghé thăm bạn thường xuyên nhất khi làm việc hoặc học? Bạn sẽ thử cách đối trị nào?",
  quiz:[
   {q:"Trong ví dụ chậu nước, 'nước gợn sóng vì gió' tượng trưng cho:",o:["Sân hận","Trạo cử, hối quá (bồn chồn, áy náy)","Nghi ngờ","Tham dục"],a:1,w:"Tâm bồn chồn, không yên như mặt nước bị gió thổi."},
   {q:"Hôn trầm thụy miên là:",o:["Giận dữ","Uể oải, buồn ngủ, lười biếng","Nghi ngờ","Thèm muốn"],a:1,w:"Như rêu phủ mặt nước, làm tâm nặng nề, mờ tối."},
   {q:"Bước đầu tiên để đối trị một chướng ngại là:",o:["Ép nó biến mất","Nhận biết rõ nó đang có mặt","Trách bản thân","Bỏ việc đang làm"],a:1,w:"Gọi đúng tên giúp ta không còn bị nó điều khiển một cách vô thức."}
  ]},
{ id:"tienbac", part:1, title:"Tiền bạc và Chánh mạng", sub:"Kiếm tiền chân chính, tiêu xài có chừng mực — lời Phật dạy cho người tại gia.",
  body:`
<p>Đức Phật không dạy người tại gia phải nghèo. Ngài dạy cách <b>làm ra, giữ gìn và sử dụng</b> tài sản một cách đúng đắn.</p>
<h3>Bốn niềm vui của người tại gia (Tăng Chi Bộ, AN 4.62)</h3>
<ol>
<li><b>Vui vì có tài sản</b> — do sức lao động chân chính làm ra.</li>
<li><b>Vui vì được hưởng dụng</b> — dùng cho mình, gia đình và làm việc tốt.</li>
<li><b>Vui vì không mắc nợ</b>.</li>
<li><b>Vui vì không bị chê trách</b> — sống và làm ăn không lỗi lầm. Kinh nói niềm vui này lớn nhất.</li>
</ol>
<h3>Cách chia tài sản (Kinh Thiện Sinh, Trường Bộ DN 31)</h3>
<p>Kinh khuyên chia thu nhập làm bốn phần: <b>một phần</b> để chi dùng, <b>hai phần</b> để làm ăn, <b>một phần</b> để dành phòng khi khó khăn. Con số không phải công thức cứng, nhưng tinh thần rất rõ: chi tiêu có kế hoạch, đầu tư cho sinh kế, luôn có quỹ dự phòng.</p>
<h3>Sáu đường làm hao tài sản (DN 31)</h3>
<ul>
<li>Nghiện rượu và chất gây say</li>
<li>La cà đường phố phi thời (về đêm)</li>
<li>Mải mê hội hè, tiệc tùng</li>
<li>Cờ bạc</li>
<li>Kết bạn với người xấu</li>
<li>Lười biếng — "trời nóng quá, lạnh quá, sớm quá, muộn quá" nên không làm</li>
</ul>
<h3>Chánh mạng</h3>
<p>Kinh (AN 5.177) nêu năm nghề người tại gia không nên làm: buôn bán vũ khí, buôn người, buôn thú vật để giết thịt, buôn rượu và chất say, buôn thuốc độc. Nguyên tắc chung: kiếm sống bằng việc <b>không gây hại</b> cho người khác và chúng sinh.</p>
<div class="note"><b>Áp dụng:</b> Mỗi cuối tháng, nhìn lại sổ chi tiêu với hai câu hỏi: khoản nào thuộc "sáu đường hao tài"? Quỹ dự phòng đã có chưa? Biết đủ (<span class="pali">santuṭṭhi</span>) không phải là không muốn gì, mà là không để lòng muốn kéo mình đi.</div>`,
  reflect:"Trong sáu đường làm hao tài sản, có đường nào đang 'rò rỉ' trong chi tiêu của bạn? Bạn có thể bắt đầu thay đổi điều gì?",
  quiz:[
   {q:"Theo AN 4.62, niềm vui nào được xem là lớn nhất?",o:["Có nhiều tài sản","Được hưởng dụng","Không mắc nợ","Không bị chê trách (sống không lỗi lầm)"],a:3,w:"Ba niềm vui đầu không bằng niềm vui của một đời sống trong sạch."},
   {q:"Kinh Thiện Sinh khuyên chia tài sản thế nào?",o:["Tiêu hết, không cần để dành","1 phần chi dùng, 2 phần làm ăn, 1 phần dự phòng","Cúng dường toàn bộ","Chỉ để dành, không chi tiêu"],a:1,w:"Cân bằng giữa chi dùng, sinh kế và dự phòng."},
   {q:"Nghề nào thuộc năm nghề không nên làm (AN 5.177)?",o:["Buôn bán gạo","Sửa chữa máy móc","Buôn bán vũ khí","Dạy học"],a:2,w:"Năm nghề: vũ khí, buôn người, thú vật để giết thịt, chất say, thuốc độc."}
  ]},
{ id:"quanhe", part:1, title:"Gia đình, bạn bè, nơi làm việc", sub:"Kinh Thiện Sinh: các mối quan hệ là trách nhiệm hai chiều.",
  body:`
<p>Chàng thanh niên Thiện Sinh (<span class="pali">Sigāla</span>) mỗi sáng lạy sáu phương theo lời cha dặn mà không hiểu vì sao. Đức Phật giải thích lại (Trường Bộ, DN 31): lạy sáu phương thật sự là <b>chăm sóc sáu mối quan hệ</b> trong đời.</p>
<div class="tbl-wrap"><table>
<tr><th>Phương</th><th>Mối quan hệ</th><th>Ví dụ trách nhiệm</th></tr>
<tr><td>Đông</td><td>Cha mẹ – con cái</td><td>Con phụng dưỡng cha mẹ, giữ gìn gia đình; cha mẹ dạy con điều lành, lo cho con học nghề</td></tr>
<tr><td>Nam</td><td>Thầy – trò</td><td>Trò chăm chỉ, tôn kính; thầy dạy tận tình, không giấu nghề</td></tr>
<tr><td>Tây</td><td>Vợ – chồng</td><td>Tôn trọng, chung thủy, tin tưởng giao việc nhà, chia sẻ</td></tr>
<tr><td>Bắc</td><td>Bạn bè</td><td>Rộng lượng, nói lời ái ngữ, giúp đỡ, giữ chữ tín</td></tr>
<tr><td>Dưới</td><td>Người làm chủ – người làm công</td><td>Chủ giao việc vừa sức, trả lương đủ, chăm sóc khi ốm, cho nghỉ đúng lúc; người làm việc tận tâm, trung thực</td></tr>
<tr><td>Trên</td><td>Người tu – người tại gia</td><td>Tôn trọng, hỗ trợ; người tu chỉ dạy điều lành</td></tr>
</table></div>
<h3>Bạn thật và bạn giả</h3>
<p>Cũng trong kinh này, Đức Phật chỉ ra bốn loại bạn giả: <b>người chỉ biết lấy</b>, <b>người chỉ giỏi nói</b>, <b>người nịnh hót</b> và <b>người rủ rê ăn chơi</b>. Và bốn loại bạn thật: <b>người giúp đỡ</b> lúc mình sa sút, <b>người chia vui sẻ khổ</b>, <b>người khuyên điều lợi ích</b> (kể cả khi khó nghe), và <b>người có lòng thương</b>, vui khi mình tốt lên.</p>
<h3>Tứ nhiếp pháp — bốn cách gắn kết lòng người</h3>
<ul>
<li><b>Bố thí</b> — cho đi: vật chất, thời gian, hiểu biết.</li>
<li><b>Ái ngữ</b> — nói lời dễ thương, chân thật.</li>
<li><b>Lợi hành</b> — làm việc có ích cho người.</li>
<li><b>Đồng sự</b> — cùng làm, cùng chịu, không đứng ngoài.</li>
</ul>
<div class="note"><b>Điểm đặc biệt:</b> Hơn 2.500 năm trước, kinh đã nói trách nhiệm của người chủ đối với người làm công — không chỉ chiều ngược lại. Mọi mối quan hệ bền vững đều đi hai chiều.</div>`,
  reflect:"Trong sáu phương, mối quan hệ nào bạn đang chăm sóc chưa đủ? Một hành động cụ thể bạn có thể làm tuần này là gì?",
  quiz:[
   {q:"Theo Kinh Thiện Sinh, 'lạy sáu phương' thực chất là:",o:["Cúng các vị thần sáu hướng","Chăm sóc sáu mối quan hệ trong đời","Nghi lễ buổi sáng","Thiền định"],a:1,w:"Đức Phật chuyển một nghi lễ thành bài học về trách nhiệm trong các mối quan hệ."},
   {q:"Người nào là bạn thật theo DN 31?",o:["Người chỉ biết nịnh","Người rủ đi chơi khắp nơi","Người khuyên điều lợi ích kể cả khi khó nghe","Người hứa nhiều nhưng không làm"],a:2,w:"Bạn khuyên điều lợi ích là một trong bốn loại bạn thật."},
   {q:"Tứ nhiếp pháp gồm:",o:["Từ, bi, hỷ, xả","Bố thí, ái ngữ, lợi hành, đồng sự","Giới, định, tuệ, giải thoát","Khổ, tập, diệt, đạo"],a:1,w:"Bốn cách để gắn kết và nâng đỡ người khác."}
  ]},
{ id:"hanhphuc", part:1, title:"Hạnh phúc ở đâu", sub:"Kinh Điềm Lành: 38 điều làm nên một đời sống tốt đẹp.",
  body:`
<p>Chư thiên và loài người đã suy nghĩ mãi mà chưa rõ: điều gì mới thật là điềm lành, là phúc lớn nhất? Câu trả lời của Đức Phật là Kinh Điềm Lành (<span class="pali">Maṅgala Sutta</span>, Kinh Tập Sn 2.4) — một danh sách đi từ việc rất đời thường tới mức cao nhất của tâm.</p>
<h3>Đi từ gần tới xa</h3>
<div class="tbl-wrap"><table>
<tr><th>Nhóm</th><th>Một số điềm lành trong kinh</th></tr>
<tr><td><b>Môi trường sống</b></td><td>Không gần kẻ ác, thân cận người trí; sống nơi thích hợp; hướng tâm đúng đắn</td></tr>
<tr><td><b>Năng lực</b></td><td>Học rộng; có nghề nghiệp giỏi; biết giữ kỷ luật; nói lời khéo léo</td></tr>
<tr><td><b>Gia đình, công việc</b></td><td>Phụng dưỡng cha mẹ; chăm lo vợ con; công việc không rối ren</td></tr>
<tr><td><b>Sống cho người</b></td><td>Bố thí; sống đúng đạo lý; giúp đỡ bà con; làm việc không lỗi lầm</td></tr>
<tr><td><b>Rèn tâm</b></td><td>Tránh điều ác; không dùng chất say; không buông lung</td></tr>
<tr><td><b>Phẩm chất</b></td><td>Tôn kính; khiêm nhường; <b>biết đủ</b>; <b>biết ơn</b>; nghe Pháp đúng lúc</td></tr>
<tr><td><b>Tu tập</b></td><td>Nhẫn nại; dễ nghe lời khuyên; gặp người tu; đàm luận đạo lý</td></tr>
<tr><td><b>Cao nhất</b></td><td>Thấy Thánh đế; chứng Niết-bàn; <b>tâm không dao động trước tám ngọn gió đời</b>, không sầu, an ổn</td></tr>
</table></div>
<h3>Ba điều đáng để ý</h3>
<ul>
<li>Danh sách <b>bắt đầu bằng việc chọn người để gần</b> — môi trường quyết định rất nhiều.</li>
<li><b>Nghề nghiệp giỏi</b> và <b>công việc không rối ren</b> được tính là phúc — làm việc tốt cũng là tu.</li>
<li>Đích đến là một tâm vững trước được–mất, khen–chê (bài "Tám ngọn gió đời"). Hạnh phúc không nằm ở việc gió ngừng thổi, mà ở chỗ mình không bị thổi bay.</li>
</ul>
<div class="note"><b>Áp dụng:</b> Biết ơn (<span class="pali">kataññutā</span>) là điềm lành dễ thực hành nhất. Mỗi tối thử ghi ba điều mình biết ơn trong ngày — một người đã giúp, một việc suôn sẻ, một điều nhỏ dễ chịu.</div>`,
  reflect:"Trong các điềm lành trên, điều nào bạn đã có (và có thể biết ơn), điều nào bạn muốn vun trồng thêm trong năm tới?",
  quiz:[
   {q:"Kinh Điềm Lành mở đầu bằng điềm lành nào?",o:["Chứng Niết-bàn","Không gần kẻ ác, thân cận người trí","Có nhiều tài sản","Thờ cúng thần linh"],a:1,w:"Môi trường và người mình gần gũi là nền tảng đầu tiên."},
   {q:"Nghề nghiệp giỏi và công việc không rối ren được kinh xem là:",o:["Trở ngại cho việc tu","Một điềm lành","Việc không liên quan đến đạo","Chỉ dành cho người xuất gia"],a:1,w:"Đời sống tại gia làm tốt cũng là một phần của con đường."},
   {q:"Điềm lành cao nhất liên quan đến tám ngọn gió đời là:",o:["Chỉ gặp gió thuận","Tránh xa xã hội","Tâm không dao động khi tiếp xúc với các pháp thế gian","Được mọi người khen"],a:2,w:"Hạnh phúc không ở chỗ gió ngừng thổi, mà ở tâm vững vàng."}
  ]},
{ id:"dianguc18", part:2, title:"18 tầng địa ngục: đọc cho đúng", sub:"Mười tám tội lỗi trong tín ngưỡng dân gian, chúng đến từ đâu, và Phật pháp nhìn chúng thế nào.",
  body:`
<p>Gần như ai lớn lên ở Việt Nam cũng từng nghe về "mười tám tầng địa ngục": nói dối thì bị rút lưỡi, gian tham thì bị cưa, bất hiếu thì xuống ao máu. Những hình ảnh này có trong tranh chùa, sách khuyến thiện, phim Tây Du Ký. Bài này kể lại danh sách phổ biến nhất, tìm hiểu nó đến từ đâu, và đặt nó cạnh lời Phật dạy để thấy phần nào là giáo lý, phần nào là văn hóa dân gian.</p>
<h3>Chúng đến từ đâu</h3>
<ul>
<li><b>Kinh điển sớm.</b> Kinh <i>Thập Bát Nê Lê</i> (泥犁 là phiên âm chữ <span class="pali">niraya</span>), do ngài An Thế Cao dịch sang chữ Hán thời Đông Hán, đã nói đến mười tám địa ngục. Nhưng "mười tám" ở đây là mười tám cảnh khổ khác nhau về <b>thời gian chịu quả</b> và <b>mức độ khổ</b>, không phải mười tám tầng chồng lên nhau như một tòa nhà.</li>
<li><b>Hệ thống khác trong kinh.</b> Kinh Thế Ký (Trường A-hàm) nói đến tám đại địa ngục, mỗi cái có mười sáu tiểu địa ngục. Luận Câu-xá thêm tám địa ngục lạnh. Nghĩa là ngay trong kinh luận, con số và cách chia cũng không thống nhất.</li>
<li><b>Văn học dân gian.</b> Danh sách mười tám tầng có tên gọi (rút lưỡi, cắt kéo, cây sắt…) chủ yếu hình thành sau này, khi niềm tin Phật giáo hòa với quan niệm âm phủ của Trung Hoa và luân lý Nho giáo. Thời Minh – Thanh, tiểu thuyết và các sách khuyến thiện như <i>Ngọc Lịch Bảo Sao</i> phổ biến hình ảnh mười điện Diêm Vương và các tầng hình phạt. Danh sách này có nhiều dị bản: tên, thứ tự và tội của từng tầng mỗi nơi kể một khác.</li>
</ul>
<h3>Mười tám tầng theo một dị bản phổ biến</h3>
<p>Dưới đây chỉ ghi tên tầng và tội. Cột cuối là cách đọc lại theo đời sống hôm nay, do người viết bài gợi ý.</p>
<div class="tbl-wrap"><table>
<tr><th>#</th><th>Tầng</th><th>Tội theo truyện dân gian</th><th>Ngày nay có thể là</th></tr>
<tr><td>1</td><td><b>Rút lưỡi</b> (Bạt thiệt)</td><td>Ly gián, vu khống, nói dối, lẻo mép lừa người</td><td>Tung tin giả, bịa chuyện về đồng nghiệp</td></tr>
<tr><td>2</td><td><b>Cắt kéo</b> (Tiễn đao)</td><td>Xúi giục, mai mối để phá hôn nhân của người khác</td><td>Chen vào và đẩy một gia đình đến đổ vỡ</td></tr>
<tr><td>3</td><td><b>Cây sắt</b> (Thiết thụ)</td><td>Chia rẽ cha con, anh em, vợ chồng</td><td>Gieo nghi kỵ trong nhà, kéo bè phái trong nhóm</td></tr>
<tr><td>4</td><td><b>Gương nghiệp</b> (Nghiệt kính)</td><td>Phạm tội rồi che giấu, chạy chọt để thoát tội</td><td>Sửa số liệu, giấu lỗi, đổ lỗi cho người khác</td></tr>
<tr><td>5</td><td><b>Lồng hấp</b> (Chưng lung)</td><td>Ngồi lê đôi mách, đặt điều hại người, chửi mắng</td><td>Bình luận ác ý, "bóc phốt" khi chưa rõ thật giả</td></tr>
<tr><td>6</td><td><b>Cột đồng</b> (Đồng trụ)</td><td>Cố ý phóng hỏa, đốt để phi tang hay trả thù</td><td>Cố ý gây hư hại tài sản, phá hoại để trả đũa</td></tr>
<tr><td>7</td><td><b>Núi đao</b> (Đao sơn)</td><td>Giết hại trâu, ngựa, chó, mèo và các sinh vật</td><td>Giết hại vô cớ, tàn nhẫn với sự sống</td></tr>
<tr><td>8</td><td><b>Núi băng</b> (Băng sơn)</td><td>Mưu hại chồng, ngoại tình; cờ bạc, bất hiếu, bất nhân</td><td>Phản bội người đầu gối tay ấp, bỏ mặc cha mẹ</td></tr>
<tr><td>9</td><td><b>Vạc dầu</b> (Du oa)</td><td>Trộm cướp, ức hiếp kẻ yếu, lừa bán người, vu cáo, chiếm đoạt</td><td>Lừa đảo qua mạng, bắt nạt, chiếm đoạt tài sản</td></tr>
<tr><td>10</td><td><b>Hố trâu</b> (Ngưu khanh)</td><td>Ngược đãi súc vật</td><td>Hành hạ vật nuôi, bỏ đói, bỏ rơi</td></tr>
<tr><td>11</td><td><b>Đá đè</b> (Thạch áp)</td><td>Bỏ rơi hoặc hại trẻ sơ sinh, kể cả vì trọng nam khinh nữ</td><td>Bỏ rơi, bạo hành con trẻ</td></tr>
<tr><td>12</td><td><b>Cối giã</b> (Thung cữu)</td><td>Phung phí lương thực; vừa ăn vừa chửi bới</td><td>Đổ bỏ thức ăn, lãng phí tài nguyên</td></tr>
<tr><td>13</td><td><b>Ao máu</b> (Huyết trì)</td><td>Bất kính với người, bất hiếu, sống không ngay thẳng</td><td>Coi thường người khác, sống luồn lách</td></tr>
<tr><td>14</td><td><b>Uổng tử</b></td><td>Người tự kết liễu đời mình</td><td>Xem phần lưu ý bên dưới</td></tr>
<tr><td>15</td><td><b>Phanh thây</b> (Trách hình)</td><td>Đào mồ, trộm mộ</td><td>Xúc phạm người đã khuất, phá di tích</td></tr>
<tr><td>16</td><td><b>Núi lửa</b> (Hỏa sơn)</td><td>Tham ô, hối lộ, trộm cắp, cướp bóc; tu sĩ phạm giới</td><td>Nhận "phong bì", lấy của công làm của riêng</td></tr>
<tr><td>17</td><td><b>Cối xay</b> (Thạch ma)</td><td>Quan tham ức hiếp dân, phung phí lương thực, trộm cắp</td><td>Dùng chức quyền chèn ép người dưới</td></tr>
<tr><td>18</td><td><b>Cưa</b> (Đao cứ)</td><td>Ăn bớt vật liệu, lừa trên dối dưới, buôn người, buôn bán gian lận</td><td>Rút ruột công trình, hàng giả, cân điêu</td></tr>
</table></div>
<div class="note"><b>Đọc với con mắt hôm nay.</b> Một số "tội" phản ánh lễ giáo của thời đó hơn là đạo đức phổ quát. Ví dụ ở tầng 2, nhiều bản xem việc khuyên người góa phụ tái giá là tội. Ngày nay, pháp luật và đạo đức đều tôn trọng quyền của mỗi người tự quyết định hôn nhân của mình. Vì vậy, nên giữ lấy tinh thần (đừng phá hoại hạnh phúc của người khác) chứ không giữ nguyên câu chữ.</div>
<div class="note"><b>Về tầng "Uổng tử".</b> Truyện dân gian đặt người tự tử vào địa ngục để răn người sống đừng hủy hoại thân mạng. Phật pháp cũng dạy rằng thân người khó được và cái chết không làm nghiệp hay nỗi khổ biến mất. Nhưng người đang đau khổ cần được lắng nghe và giúp đỡ, chứ không cần thêm sợ hãi. Nếu bạn hoặc người thân đang có ý nghĩ tự hại, hãy nói ngay với một người bạn tin cậy. Khi nguy cấp, gọi <b>115</b>. Có thể tìm đường dây hỗ trợ tâm lý tại Việt Nam ở <a href="https://findahelpline.com/countries/vn" target="_blank" rel="noopener">findahelpline.com</a>.</div>
<h3>Gom lại: mười tám tội chỉ là vài gốc</h3>
<div class="tbl-wrap"><table>
<tr><th>Gốc</th><th>Các tầng</th><th>Ứng với lời Phật dạy</th></tr>
<tr><td><b>Lời nói</b></td><td>1, 3, 5</td><td>Bốn khẩu nghiệp: nói dối, nói đâm thọc, nói ác, nói vô ích</td></tr>
<tr><td><b>Gia đình, ân nghĩa</b></td><td>2, 8, 13</td><td>Kinh Thiện Sinh: bổn phận hai chiều giữa cha mẹ – con cái, vợ – chồng</td></tr>
<tr><td><b>Giết hại, tàn nhẫn</b></td><td>6, 7, 10, 11</td><td>Giới thứ nhất: không sát sinh, nuôi lòng từ bi</td></tr>
<tr><td><b>Lấy của không cho</b></td><td>9, 16, 17, 18</td><td>Giới thứ hai và Chánh mạng: không trộm cắp, không buôn gian bán lận</td></tr>
<tr><td><b>Gian dối, che giấu</b></td><td>4</td><td>Tàm và quý: biết hổ thẹn và biết sợ điều ác</td></tr>
<tr><td><b>Phung phí, bất kính</b></td><td>12, 15</td><td>Biết đủ, biết ơn những gì mình đang có</td></tr>
</table></div>
<p>Nếu bỏ hết hình ảnh vạc dầu, núi đao, phần còn lại chính là Ngũ giới và Thập thiện. Dân gian chỉ "vẽ" chúng ra cho người không đọc kinh cũng hiểu và nhớ được.</p>
<h3>Phật pháp nhìn địa ngục thế nào</h3>
<ul>
<li><b>Không có ai đứng ra trừng phạt.</b> Trong Phật giáo, địa ngục (<span class="pali">niraya</span>) là một cảnh giới khổ do ác nghiệp của chính mình chín muồi. Không có vị thần nào nổi giận rồi ra án. Vai trò Diêm Vương, phán quan là lớp văn hóa thêm vào sau này.</li>
<li><b>Không vĩnh viễn.</b> Khi quả của nghiệp đã trả hết thì chúng sinh rời cảnh giới đó, như mọi pháp hữu vi khác. Kinh Thập Bát Nê Lê đo các địa ngục bằng thời gian chính là vì vậy.</li>
<li><b>Lời cảnh báo nằm ngay trong đời.</b> Trong Kinh Thiên Sứ (<span class="pali">Devadūta Sutta</span>, Trung Bộ 130), Diêm Vương hỏi người tội rằng khi còn sống họ có thấy năm "sứ giả" không: một em bé sơ sinh, một người già, một người bệnh, một người phạm tội bị xử phạt, và một người chết. Người ấy đều đã thấy, nhưng không nghĩ rằng việc đó cũng sẽ đến với mình, nên không lo làm điều lành. Nghĩa là những lời nhắc nhở không đến từ cõi âm mà đến từ chính những cảnh mình gặp hằng ngày.</li>
<li><b>Tâm đi trước.</b> Câu đầu Kinh Pháp Cú dạy rằng ý dẫn đầu mọi việc: làm hay nói với tâm ô nhiễm thì khổ theo sau như bánh xe lăn theo chân con vật kéo. Nhìn theo cách này, nhiều "tầng địa ngục" đã có mặt ngay đời này. Người hay nói dối sống trong nỗi lo bị lộ. Người chia rẽ gia đình cuối cùng ngồi một mình giữa nhà. Người gian lận thì luôn phải nhìn trước ngó sau.</li>
</ul>
<div class="quote">Vì sợ bị phạt mà tránh điều ác là bước đầu. Hiểu rõ vì sao điều ác gây khổ cho mình và người, rồi tự mình không muốn làm, mới là chỗ Phật pháp muốn dẫn tới.<small>Tinh thần của bài Kinh Kalama và hai pháp tàm – quý</small></div>
<div class="note"><b>Áp dụng:</b> Chọn một dòng trong bảng mà bạn thấy mình hay vướng nhất, có thể chỉ là chuyện nhỏ như nói thêm nói bớt hay đổ bỏ đồ ăn. Trong một tuần, mỗi tối nhìn lại xem hôm đó mình đã tránh được bao nhiêu lần. Gương nghiệp không cần đợi đến lúc chết mới soi, mỗi tối tự soi là đủ.</div>
<p class="hint">Nguồn tham khảo: <a href="https://ntireader.org/words/7002990.html" target="_blank" rel="noopener">Kinh Thập Bát Nê Lê (T 731)</a> · <a href="https://suttacentral.net/mn130" target="_blank" rel="noopener">Kinh Thiên Sứ, MN 130</a> · <a href="https://suttacentral.net/dhp1-20" target="_blank" rel="noopener">Pháp Cú 1</a> · <a href="https://en.wikipedia.org/wiki/Diyu" target="_blank" rel="noopener">Diyu (Wikipedia)</a> · <a href="https://www.sohu.com/a/327382266_100132429" target="_blank" rel="noopener">một dị bản 18 tầng (Sohu)</a> · <a href="https://uptogo.com.tw/?p=1599837" target="_blank" rel="noopener">lịch sử hình thành (UpToGo)</a></p>
`,
  reflect:"Trong mười tám dòng ở bảng trên, dòng nào bạn thấy gần với đời sống của mình nhất, và một việc nhỏ nào bạn có thể làm từ tuần này để tránh nó?",
  quiz:[
   {q:"Trong Kinh Thập Bát Nê Lê, con số 'mười tám' chỉ điều gì?",o:["Mười tám tầng chồng lên nhau dưới lòng đất","Mười tám cảnh khổ khác nhau về thời gian và mức độ khổ","Mười tám vị phán quan","Mười tám kiếp tái sinh"],a:1,w:"'Tầng' không phải là tầng lầu. Kinh phân biệt các địa ngục theo thời gian chịu quả và mức độ khổ."},
   {q:"Trong Kinh Thiên Sứ (MN 130), năm 'sứ giả' là gì?",o:["Năm vị thiên thần báo mộng","Năm vị quan âm phủ","Những cảnh trong đời như trẻ sơ sinh, người già, người bệnh, người bị xử phạt, người chết","Năm điều răn khắc trên bia đá"],a:2,w:"Lời nhắc nhở có sẵn trong đời thường. Người tội đã thấy cả năm mà không tự nhắc mình làm điều lành."},
   {q:"Theo Phật pháp, lý do sâu nhất để tránh điều ác là:",o:["Sợ Diêm Vương xử phạt","Để chắc chắn được lên cõi trời","Thấy rõ điều ác gây khổ cho mình và người, nên tự mình không muốn làm","Vì pháp luật cấm"],a:2,w:"Sợ hãi chỉ là bước đầu. Tàm – quý và hiểu biết mới giữ cho mình vững lâu dài."}
  ]}

];

const PARTS = ["Phần I · Căn bản", "Phần II · Phật pháp trong đời sống", "Phần III · Hiểu đúng tín ngưỡng"];
const partOf = l => l.part || 0;

const CARDS = [
 ["Phật","Buddha","Người đã tỉnh thức"],["Pháp","Dhamma","Giáo lý và chân lý Đức Phật chỉ ra"],["Tăng","Saṅgha","Cộng đồng người tu tập"],
 ["Khổ","Dukkha","Sự bất toại nguyện, không trọn vẹn"],["Khát ái","Taṇhā","Sự thèm muốn không ngừng — gốc của khổ"],["Niết-bàn","Nibbāna","Sự dập tắt tham, sân, si"],
 ["Trung đạo","Majjhimā paṭipadā","Con đường tránh hai cực buông thả và khổ hạnh"],["Chánh niệm","Sammā sati","Biết rõ những gì đang diễn ra trong hiện tại"],
 ["Giới","Sīla","Đạo đức trong lời nói và hành động"],["Định","Samādhi","Tâm an trú, tập trung"],["Tuệ","Paññā","Hiểu biết sáng suốt, thấy đúng bản chất"],
 ["Vô thường","Anicca","Mọi thứ đều thay đổi"],["Vô ngã","Anattā","Không có cái tôi cố định, độc lập"],["Uẩn","Khandha","Năm nhóm cấu thành con người: sắc, thọ, tưởng, hành, thức"],
 ["Thọ","Vedanā","Cảm giác dễ chịu, khó chịu hoặc trung tính"],["Nghiệp","Kamma","Hành động có tác ý"],["Tác ý","Cetanā","Ý định đằng sau hành động"],
 ["Luân hồi","Saṃsāra","Vòng sinh tử tiếp nối"],["Duyên khởi","Paṭicca-samuppāda","Mọi thứ nương vào nhau mà sinh khởi"],["Vô minh","Avijjā","Không thấy rõ bản chất sự vật"],
 ["Bát phong","Lokadhamma","Tám pháp thế gian: được–mất, danh–vô danh, khen–chê, vui–khổ"],["Triền cái","Nīvaraṇa","Năm chướng ngại che lấp tâm"],
 ["Biết đủ","Santuṭṭhi","Bằng lòng với những gì chân chính mình có"],["Biết ơn","Kataññutā","Nhận ra và ghi nhớ điều tốt người khác đã làm cho mình"],
 ["Nhẫn nại","Khanti","Kiên nhẫn chịu đựng mà không sinh tâm sân"],["Không buông lung","Appamāda","Tỉnh giác, cẩn trọng, không lơ là"],
 ["Thiện tri thức","Kalyāṇamitta","Bạn lành, người dẫn dắt mình theo điều tốt"],["Tứ nhiếp pháp","Saṅgahavatthu","Bố thí, ái ngữ, lợi hành, đồng sự"],
 ["Địa ngục","Niraya","Cảnh giới khổ do ác nghiệp chín muồi, không vĩnh viễn"],["Tàm","Hiri","Biết hổ thẹn với điều ác"],["Quý","Ottappa","Biết sợ hậu quả của điều ác"],
 ["Từ","Mettā","Mong người khác được an vui"],["Bi","Karuṇā","Mong người khác bớt khổ"],["Hỷ","Muditā","Vui với niềm vui của người khác"],["Xả","Upekkhā","Tâm bình thản, không thiên vị"]
];

const $ = id => document.getElementById(id);
const ROOT = document.querySelector(".cp");
const toTop = () => { const y = ROOT.getBoundingClientRect().top + window.scrollY - 90; if (window.scrollY > y) window.scrollTo({top: y}); };
const KEY = "loivao-chanhphap-v1";
let state = {done:{}, notes:{}, cur:0};
try { const s = JSON.parse(localStorage.getItem(KEY) || "null"); if (s) state = Object.assign(state, s); } catch (e) {}
function save(){ try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }

function drawWheel(){
  let s = "", k = "";
  const N = LESSONS.length, step = 360/N;
  for (let i = 0; i < N; i++) {
    const a = (i*step-90)*Math.PI/180, x1 = 100+18*Math.cos(a), y1 = 100+18*Math.sin(a), x2 = 100+78*Math.cos(a), y2 = 100+78*Math.sin(a), x3 = 100+90*Math.cos(a), y3 = 100+90*Math.sin(a);
    const on = state.done[LESSONS[i].id] ? " on" : "";
    s += `<line class="spoke${on}" x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}"/>`;
    k += `<circle class="knob" cx="${x3.toFixed(1)}" cy="${y3.toFixed(1)}" r="5"/>`;
  }
  $("spokes").innerHTML = s; $("knobs").innerHTML = k;
  $("doneCount").textContent = LESSONS.filter(l => state.done[l.id]).length;
  $("totalCount").textContent = N;
}

function drawNav(){
  const nav = $("cpNav");
  nav.innerHTML = LESSONS.map((l,i) => (i === 0 || partOf(l) !== partOf(LESSONS[i-1]) ? `<div class="navhd">${PARTS[partOf(l)]}</div>` : "") + `<button class="lnk${state.done[l.id]?" done":""}" data-i="${i}" aria-current="${state.cur===i}"><span class="dot"></span>${l.title}</button>`).join("")
   + `<div class="navsep"></div><button class="lnk" data-i="fc" aria-current="${state.cur==="fc"}"><span class="dot" style="border-style:dashed"></span>Thẻ thuật ngữ</button>`;
  const cur = nav.querySelector('.lnk[aria-current="true"]');
  if (cur) { const side = nav.closest(".cp-side"), horiz = getComputedStyle(nav).flexDirection === "row";
    if (horiz) nav.scrollLeft = cur.offsetLeft - nav.offsetLeft - 8;
    else if (side && side.scrollHeight > side.clientHeight) { const r = cur.getBoundingClientRect(), sr = side.getBoundingClientRect(); if (r.bottom > sr.bottom || r.top < sr.top) side.scrollTop += r.top - sr.top - sr.height/2; } }
  nav.querySelectorAll(".lnk").forEach(b => b.onclick = () => { state.cur = b.dataset.i === "fc" ? "fc" : +b.dataset.i; save(); render(); toTop(); });
}

function render(){ stopBreath(); if (state.cur !== "fc" && !LESSONS[state.cur]) state.cur = 0; drawNav(); drawWheel(); state.cur === "fc" ? renderCards() : renderLesson(state.cur); }

function renderLesson(i){
  const L = LESSONS[i], m = $("cpMain");
  m.innerHTML = `
  <div class="lesson-head"><div class="eyebrow">${PARTS[partOf(L)]} · Bài ${i+1} / ${LESSONS.length}</div><h2>${L.title}</h2><p class="sub">${L.sub}</p></div>
  <article class="prose">${L.body}</article>
  <section class="block"><h3>Suy ngẫm</h3><p class="hint">${L.reflect}</p>
    <label for="note-${L.id}" style="position:absolute;left:-9999px">Ghi chú suy ngẫm</label>
    <textarea id="note-${L.id}" placeholder="Viết suy nghĩ của bạn… (chỉ lưu trong trình duyệt này)">${(state.notes[L.id]||"").replace(/</g,"&lt;")}</textarea>
    <div class="saved" id="saved"></div></section>
  <section class="block"><h3>Tự kiểm tra</h3><p class="hint">Trả lời đúng cả 3 câu để thắp nan hoa của bài này.</p><div id="quiz"></div>
    <div class="score"><span id="scoreTxt"></span><button class="cpb ghost" id="retry" hidden>Làm lại</button></div></section>
  <div class="pager">
    ${i>0?`<button class="cpb ghost" id="prev">← ${LESSONS[i-1].title}</button>`:"<span></span>"}
    ${i<LESSONS.length-1?`<button class="cpb" id="next">${LESSONS[i+1].title} →</button>`:`<button class="cpb" id="next">Ôn thẻ thuật ngữ →</button>`}
  </div>`;
  const ta = m.querySelector("textarea"); let t;
  ta.oninput = () => { state.notes[L.id] = ta.value; clearTimeout(t); t = setTimeout(() => { save(); $("saved").textContent = "Đã lưu"; }, 400); };
  buildQuiz(L);
  const p = $("prev"); if (p) p.onclick = () => { state.cur = i-1; save(); render(); toTop(); };
  $("next").onclick = () => { state.cur = i < LESSONS.length-1 ? i+1 : "fc"; save(); render(); toTop(); };
  if (L.id === "thuchanh") initBreath();
}

function buildQuiz(L){
  const box = $("quiz"); let answered = 0, correct = 0;
  box.innerHTML = L.quiz.map((q,qi) => `<div class="qq"><p>${qi+1}. ${q.q}</p><div class="opts">${q.o.map((o,oi) => `<button class="opt" data-q="${qi}" data-o="${oi}">${o}</button>`).join("")}</div><div class="why" hidden></div></div>`).join("");
  const txt = $("scoreTxt"), rt = $("retry");
  txt.textContent = state.done[L.id] ? "✓ Bạn đã hoàn thành bài này." : "";
  box.querySelectorAll(".opt").forEach(b => b.onclick = () => {
    const qi = +b.dataset.q, oi = +b.dataset.o, q = L.quiz[qi], wrap = b.closest(".qq");
    wrap.querySelectorAll(".opt").forEach(x => { x.disabled = true; if (+x.dataset.o === q.a) x.classList.add("right"); });
    if (oi !== q.a) b.classList.add("wrong"); else correct++;
    const w = wrap.querySelector(".why"); w.hidden = false; w.textContent = (oi === q.a ? "Đúng. " : "Chưa đúng. ") + q.w;
    answered++;
    if (answered === L.quiz.length) {
      if (correct === L.quiz.length) { state.done[L.id] = true; save(); drawWheel(); drawNav(); txt.textContent = `${correct}/${L.quiz.length} — Nan hoa đã được thắp sáng.`; }
      else { txt.textContent = `${correct}/${L.quiz.length} — Đọc lại phần giải thích rồi thử lại nhé.`; }
      rt.hidden = false; rt.onclick = () => buildQuiz(L);
    }
  });
  rt.hidden = true;
}

let fcI = 0, fcOrder = CARDS.map((_,i) => i);
function renderCards(){
  const m = $("cpMain");
  m.innerHTML = `<div class="lesson-head"><div class="eyebrow">Ôn tập</div><h2>Thẻ thuật ngữ</h2><p class="sub">${CARDS.length} thuật ngữ Việt – Pali cốt lõi. Chạm vào thẻ để lật.</p></div>
  <div class="fc-stage"><button class="cpc" id="cpCard" aria-label="Lật thẻ"><div class="face front"><div class="term" id="fT"></div><div class="pl" id="fP"></div><span class="tap">chạm để lật</span></div><div class="face back"><div class="def" id="fD"></div></div></button>
  <div class="fc-ctrl"><button class="cpb ghost" id="fPrev">← Trước</button><span class="fc-count" id="fC"></span><button class="cpb ghost" id="fShuf">Xáo thẻ</button><button class="cpb" id="fNext">Sau →</button></div></div>`;
  const card = $("cpCard");
  const show = () => { const c = CARDS[fcOrder[fcI]]; card.classList.remove("flip"); $("fT").textContent = c[0]; $("fP").textContent = c[1]; $("fD").textContent = c[2]; $("fC").textContent = `${fcI+1} / ${CARDS.length}`; };
  card.onclick = () => card.classList.toggle("flip");
  $("fPrev").onclick = () => { fcI = (fcI-1+CARDS.length) % CARDS.length; show(); };
  $("fNext").onclick = () => { fcI = (fcI+1) % CARDS.length; show(); };
  $("fShuf").onclick = () => { for (let i = fcOrder.length-1; i > 0; i--) { const j = Math.floor(Math.random()*(i+1)); [fcOrder[i], fcOrder[j]] = [fcOrder[j], fcOrder[i]]; } fcI = 0; show(); };
  show();
}

let bInt = null, bPh = null;
function stopBreath(){ clearInterval(bInt); clearInterval(bPh); bInt = bPh = null; }
function initBreath(){
  const btn = $("breathBtn"), c = $("circle"), cue = $("cue"), tm = $("timer");
  const fmt = s => String(Math.floor(s/60)).padStart(2,"0") + ":" + String(s%60).padStart(2,"0");
  btn.onclick = () => {
    if (bInt) { stopBreath(); c.classList.remove("in"); cue.textContent = "Sẵn sàng"; tm.textContent = "05:00"; btn.textContent = "Bắt đầu 5 phút"; return; }
    let left = 300, inhale = true; btn.textContent = "Dừng";
    const phase = () => { c.classList.toggle("in", inhale); cue.textContent = inhale ? "Thở vào" : "Thở ra"; inhale = !inhale; };
    phase(); bPh = setInterval(phase, 4000);
    bInt = setInterval(() => { left--; tm.textContent = fmt(left); if (left <= 0) { stopBreath(); c.classList.remove("in"); cue.textContent = "Hoàn thành"; btn.textContent = "Bắt đầu lại"; } }, 1000);
  };
}
render();
})();
