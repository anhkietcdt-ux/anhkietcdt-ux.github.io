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
  ]}
];

const CARDS = [
 ["Phật","Buddha","Người đã tỉnh thức"],["Pháp","Dhamma","Giáo lý và chân lý Đức Phật chỉ ra"],["Tăng","Saṅgha","Cộng đồng người tu tập"],
 ["Khổ","Dukkha","Sự bất toại nguyện, không trọn vẹn"],["Khát ái","Taṇhā","Sự thèm muốn không ngừng — gốc của khổ"],["Niết-bàn","Nibbāna","Sự dập tắt tham, sân, si"],
 ["Trung đạo","Majjhimā paṭipadā","Con đường tránh hai cực buông thả và khổ hạnh"],["Chánh niệm","Sammā sati","Biết rõ những gì đang diễn ra trong hiện tại"],
 ["Giới","Sīla","Đạo đức trong lời nói và hành động"],["Định","Samādhi","Tâm an trú, tập trung"],["Tuệ","Paññā","Hiểu biết sáng suốt, thấy đúng bản chất"],
 ["Vô thường","Anicca","Mọi thứ đều thay đổi"],["Vô ngã","Anattā","Không có cái tôi cố định, độc lập"],["Uẩn","Khandha","Năm nhóm cấu thành con người: sắc, thọ, tưởng, hành, thức"],
 ["Thọ","Vedanā","Cảm giác dễ chịu, khó chịu hoặc trung tính"],["Nghiệp","Kamma","Hành động có tác ý"],["Tác ý","Cetanā","Ý định đằng sau hành động"],
 ["Luân hồi","Saṃsāra","Vòng sinh tử tiếp nối"],["Duyên khởi","Paṭicca-samuppāda","Mọi thứ nương vào nhau mà sinh khởi"],["Vô minh","Avijjā","Không thấy rõ bản chất sự vật"],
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
  for (let i = 0; i < 8; i++) {
    const a = (i*45-90)*Math.PI/180, x1 = 100+18*Math.cos(a), y1 = 100+18*Math.sin(a), x2 = 100+78*Math.cos(a), y2 = 100+78*Math.sin(a), x3 = 100+90*Math.cos(a), y3 = 100+90*Math.sin(a);
    const on = state.done[LESSONS[i].id] ? " on" : "";
    s += `<line class="spoke${on}" x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}"/>`;
    k += `<circle class="knob" cx="${x3.toFixed(1)}" cy="${y3.toFixed(1)}" r="5"/>`;
  }
  $("spokes").innerHTML = s; $("knobs").innerHTML = k;
  $("doneCount").textContent = LESSONS.filter(l => state.done[l.id]).length;
}

function drawNav(){
  const nav = $("cpNav");
  nav.innerHTML = LESSONS.map((l,i) => `<button class="lnk${state.done[l.id]?" done":""}" data-i="${i}" aria-current="${state.cur===i}"><span class="dot"></span>${l.title}</button>`).join("")
   + `<div class="navsep"></div><button class="lnk" data-i="fc" aria-current="${state.cur==="fc"}"><span class="dot" style="border-style:dashed"></span>Thẻ thuật ngữ</button>`;
  nav.querySelectorAll(".lnk").forEach(b => b.onclick = () => { state.cur = b.dataset.i === "fc" ? "fc" : +b.dataset.i; save(); render(); toTop(); });
}

function render(){ stopBreath(); if (state.cur !== "fc" && !LESSONS[state.cur]) state.cur = 0; drawNav(); drawWheel(); state.cur === "fc" ? renderCards() : renderLesson(state.cur); }

function renderLesson(i){
  const L = LESSONS[i], m = $("cpMain");
  m.innerHTML = `
  <div class="lesson-head"><div class="eyebrow">Bài ${i+1} / ${LESSONS.length}</div><h2>${L.title}</h2><p class="sub">${L.sub}</p></div>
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
