/**
 * DI CUNG GIO - Main Interactive Controller
 * Inspiring modern trekking experience (inspired by gianglangthang.vn)
 * Zero-build vanilla ES6+ architecture
 */

// ==========================================
// 1. TOUR DATA REPOSITORY (ALL 20 TOURS)
// ==========================================
const TOURS_DATA = [
  {
    "id": 1,
    "code": "YT01",
    "slug": "yen-tu-chua-dong",
    "title": "Trekking Yên Tử – Chùa Đồng",
    "category": "spiritual",
    "subCategory": "trekking",
    "badge": "Tâm linh & Non thiêng",
    "altitudeBadge": "⛰️ 1.068m",
    "image": "assets/images/tour-yen-tu.jpg",
    "price": "550.000đ/người",
    "priceNum": 550000,
    "agencyPrice": "500.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Hàng ngày",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "Trong ngày (đi đêm)",
    "location": "Uông Bí, Quảng Ninh",
    "altitude": "1.068m",
    "trekDistance": "Khoảng 6 km (~6.000 bậc đá)",
    "difficultyLevel": 2,
    "difficultyText": "Nhẹ - Trung bình",
    "isFeatured": true,
    "reviews": 128,
    "shortSummary": "Leo đêm hơn 6.000 bậc đá non thiêng Yên Tử, đón bình minh trên đỉnh Chùa Đồng (1.068m).",
    "routeMap": "Xe đêm từ Hà Nội về chân núi Yên Tử phía Quảng Ninh. Đoàn leo đêm bằng đèn pin theo đường bậc đá cổ qua chùa Hoa Yên (khoảng 543m), chùa Một Mái, tượng An Kỳ Sinh, chùa Vân Tiêu, chạm đỉnh Chùa Đồng 1.068m lúc bình minh rồi đi bộ xuống chân núi (có thể chọn đi cáp treo xuống, tự túc).",
    "routeSteps": [
      "Hà Nội",
      "Chân núi Yên Tử",
      "Chùa Hoa Yên (543m)",
      "Chùa Một Mái",
      "Tượng An Kỳ Sinh",
      "Đỉnh Chùa Đồng (1.068m)"
    ],
    "historyStory": "Núi Yên Tử (còn gọi là Bạch Vân Sơn – núi mây trắng) là cái nôi của Thiền phái Trúc Lâm Đại Việt do Phật hoàng Trần Nhân Tông sáng lập năm 1299 sau hai lần đánh thắng quân Nguyên Mông. Chùa Đồng trên đỉnh núi được đúc hoàn toàn bằng đồng nguyên khối trên đỉnh núi lớn nhất châu Á, tọa lạc tại độ cao 1.068m giữa biển mây hùng vĩ.",
    "description": "Hành trình leo đêm núi thiêng Yên Tử: đi qua chùa Hoa Yên, chùa Một Mái, tượng An Kỳ Sinh, chạm đỉnh Chùa Đồng đúng lúc bình minh lên giữa biển mây Đông Bắc.",
    "departureDates": [
      "26/10/2026",
      "02/11/2026",
      "09/11/2026",
      "16/11/2026"
    ],
    "gallery": [
      {
        "url": "assets/images/tour-yen-tu.jpg",
        "caption": "Chóp Chùa Đồng giữa mây ngàn Yên Tử"
      },
      {
        "url": "assets/images/yen-tu-1.jpg",
        "caption": "Mái chùa đồng cổ kính linh thiêng trên đỉnh núi đá"
      },
      {
        "url": "assets/images/yen-tu-2.jpg",
        "caption": "Toàn cảnh non thiêng Yên Tử từ độ cao 1.068m"
      },
      {
        "url": "assets/images/yen-tu-3.jpg",
        "caption": "Hành hương qua Đường Tùng cổ thụ 700 năm tuổi"
      }
    ],
    "highlights": [
      "Leo đêm cung đường bậc đá cổ kính hơn 6.000 bậc giữa rừng núi Yên Tử.",
      "Đón bình minh và biển mây trên đỉnh Chùa Đồng 1.068m.",
      "Chiêm bái chùa Hoa Yên, chùa Một Mái, tượng An Kỳ Sinh dọc đường lên đỉnh."
    ],
    "itinerary": [
      {
        "day": "21:10",
        "title": "Hà Nội – Chân núi Yên Tử",
        "desc": "Xe và hướng dẫn viên đón khách tại 55 Nguyễn Quốc Trị và 489 Hoàng Quốc Việt, đi Yên Tử phía Quảng Ninh, dừng nghỉ dọc đường."
      },
      {
        "day": "00:00",
        "title": "Phổ biến lịch trình, nhận đồ",
        "desc": "Đến chân núi, nghe phổ biến lịch trình. Đoàn phát gậy leo núi, nước và đèn pin dùng suốt hành trình; cứ 8 – 10 khách có 1 leader."
      },
      {
        "day": "00:30",
        "title": "Leo đêm lên đỉnh Yên Tử",
        "desc": "Xuất phát theo đường bậc đá, nghỉ ở chùa Hoa Yên (khoảng 543m), qua chùa Một Mái và tượng An Kỳ Sinh. Tổng quãng đường khoảng 6 km, leo 4 – 6 giờ tuỳ thể lực."
      },
      {
        "day": "05:00",
        "title": "Bình minh trên đỉnh Chùa Đồng 1.068m",
        "desc": "Đón bình minh, lễ Phật và check-in mốc 1.068m tại Chùa Đồng."
      },
      {
        "day": "06:00",
        "title": "Xuống núi, ngâm chân suối Giải Oan",
        "desc": "Đi bộ xuống chân núi (hoặc tự chọn đi cáp treo, chi phí tự túc), ngâm chân tại suối Giải Oan, có thể dùng nhà tắm công cộng dưới chân núi."
      },
      {
        "day": "11:00",
        "title": "Về Hà Nội",
        "desc": "Leader tập trung đoàn lên xe (có thể sớm hơn tuỳ tốc độ xuống núi). Khoảng 16:00 về tới điểm đón ban đầu."
      }
    ],
    "included": [
      "Xe ghế ngồi khứ hồi Hà Nội – Yên Tử",
      "Hướng dẫn viên / leader nhiều kinh nghiệm (8 – 10 khách có 1 leader)",
      "Nước suối 1 chai 500ml/khách",
      "Đèn pin leo đêm, gậy leo núi, đồ y tế cơ bản",
      "Huy chương leo núi bằng gỗ",
      "Bảo hiểm du lịch 20.000.000đ/vụ/người"
    ],
    "excluded": [
      "Vé cáp treo (nếu chọn đi cáp treo xuống)"
    ],
    "preparation": [
      "Giày trekking hoặc thể thao bám tốt",
      "Áo khoác ấm (leo đêm, trên đỉnh gió lạnh)",
      "Thuốc cá nhân và sạc dự phòng"
    ]
  },
  {
    "id": 2,
    "code": "PSP01",
    "slug": "ta-xua",
    "title": "Tà Xùa – Săn mây",
    "category": "trekking",
    "subCategory": "trekking",
    "badge": "Đại dương mây",
    "altitudeBadge": "☁️ 2.868m",
    "image": "assets/images/tour-ta-xua.jpg",
    "price": "1.600.000đ/người",
    "priceNum": 1600000,
    "agencyPrice": "1.450.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Thứ 7 - Chủ Nhật hàng tuần",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "2 ngày 1 đêm",
    "location": "Bắc Yên, Sơn La",
    "altitude": "2.868m",
    "trekDistance": "Khoảng 12 km",
    "difficultyLevel": 3,
    "difficultyText": "Trung bình",
    "isFeatured": true,
    "reviews": 186,
    "shortSummary": "Ngày đầu dạo Cây Cô Đơn, Mỏm Cá Heo, thảo nguyên Tà Xùa; ngày sau xuyên rừng rêu chạm đỉnh Phu Sa Phìn 2.868m.",
    "routeMap": "Xe đêm từ Hà Nội lên Tà Xùa (Bắc Yên, Sơn La). Ngày 1 tham quan Cây Cô Đơn, Mỏm Cá Heo, thảo nguyên Tà Xùa, Đỉnh Gió. Ngày 2 xe ôm từ chân núi lên điểm leo phía Hang Chú, trekking qua rừng rêu lên đỉnh Phu Sa Phìn rồi xuống lại Hang Chú.",
    "routeSteps": [
      "Hà Nội",
      "Tà Xùa (homestay)",
      "Cây Cô Đơn – Mỏm Cá Heo",
      "Điểm leo phía Hang Chú",
      "Rừng rêu",
      "Đỉnh Phu Sa Phìn (2.868m)"
    ],
    "historyStory": "Dãy Tà Xùa hợp thành từ ba đỉnh núi cao kỳ vĩ thuộc phần đuôi kéo dài về phía Nam của dãy Hoàng Liên Sơn hùng vĩ. Nơi đây sở hữu thung lũng lòng chảo giữ mây dày đặc và lâu tan bậc nhất Việt Nam, là quê hương của những cây chè Shan Tuyết cổ thụ hàng trăm năm tuổi của người Mông.",
    "description": "Hai ngày ở Tà Xùa: một ngày nhẹ nhàng săn mây, check-in các điểm nổi tiếng quanh bản, một ngày trekking phía Hang Chú qua rừng rêu nguyên sinh lên đỉnh Phu Sa Phìn 2.868m.",
    "departureDates": [
      "01/11/2026",
      "08/11/2026",
      "15/11/2026",
      "22/11/2026"
    ],
    "gallery": [
      {
        "url": "assets/images/tour-ta-xua.jpg",
        "caption": "Biển mây bồng bềnh cuộn trào thung lũng Tà Xùa"
      },
      {
        "url": "assets/images/ta-xua-1.jpg",
        "caption": "Bình minh rực rỡ trên sống lưng khủng long Háng Đồng"
      },
      {
        "url": "assets/images/ta-xua-2.jpg",
        "caption": "Trekker check-in mỏm đá ngắm đại ngàn Tây Bắc"
      },
      {
        "url": "assets/images/hero-bg.jpg",
        "caption": "Toàn cảnh biển mây Tây Bắc lúc rạng đông"
      }
    ],
    "highlights": [
      "Săn mây và check-in Cây Cô Đơn, Mỏm Cá Heo, thảo nguyên Tà Xùa.",
      "Xuyên rừng rêu nguyên sinh, cây cổ thụ phủ rêu hoang sơ huyền ảo.",
      "Chạm đỉnh Phu Sa Phìn 2.868m, cung trek thử thách vừa phải cho người có thể lực cơ bản."
    ],
    "itinerary": [
      {
        "day": "Ngày 0",
        "title": "Hà Nội – Tà Xùa",
        "desc": "20h30 xe và hướng dẫn viên đón khách tại mặt đường Nguyễn Quốc Trị, sau đó đón tại 489 Hoàng Quốc Việt."
      },
      {
        "day": "Ngày 1",
        "title": "Tham quan Tà Xùa",
        "desc": "02h00 tới Tà Xùa, nghỉ homestay cộng đồng (khu nam, nữ riêng). 07h00 ăn sáng, cà phê ở Khe Cải. 08h00 – 11h00 tham quan Cây Cô Đơn, Mỏm Cá Heo, thảo nguyên Tà Xùa. 12h00 ăn trưa tại homestay, chiều tự do dạo trung tâm Tà Xùa, Đỉnh Gió, làng văn hoá. 18h00 ăn lẩu tối."
      },
      {
        "day": "Ngày 2",
        "title": "Hang Chú – Đỉnh Phu Sa Phìn – Hà Nội",
        "desc": "04h30 ăn sáng. 05h00 vào chân núi, đi xe ôm lên điểm bắt đầu leo, xuyên rừng rêu. 11h30 tới lán nghỉ ăn trưa rồi lên đỉnh. 13h00 xuống chân núi phía Hang Chú. 17h00 về homestay tắm rửa, ăn tối rồi lên xe, về tới Hà Nội khoảng 23h00."
      }
    ],
    "included": [
      "Xe khứ hồi Hà Nội – Tà Xùa và xe đưa đón tới điểm leo",
      "Homestay tại Tà Xùa",
      "Ăn uống theo chương trình (2 bữa sáng, 1 bữa trưa, 1 bữa tối)",
      "1 porter / 5 khách",
      "Nước suối 2 chai 500ml/khách/ngày, đồ ăn nhẹ dọc đường",
      "Gậy leo núi, đồ y tế cơ bản, huy chương leo núi",
      "Hướng dẫn viên theo sát lịch trình, hỗ trợ quay phim – chụp ảnh",
      "Bảo hiểm du lịch 20.000.000đ/vụ/người"
    ],
    "excluded": [
      "Xe ôm từ chân núi đến điểm bắt đầu leo",
      "Đồ uống ngoài bữa ăn và chi phí cá nhân",
      "Hoá đơn thuế GTGT (không lấy hoá đơn thì không phải trả)"
    ],
    "preparation": [
      "Áo khoác ấm (nhiệt độ đêm 10-14°C)",
      "Giày trekking chống trơn trượt",
      "CCCD/Hộ chiếu bản gốc",
      "Sạc dự phòng & máy ảnh"
    ]
  },
  {
    "id": 3,
    "code": "PSP02",
    "slug": "phu-sa-phin",
    "title": "Phu Sa Phìn – Hang Chú & Sống lưng khủng long",
    "category": "trekking",
    "subCategory": "trekking",
    "badge": "Sống lưng khủng long",
    "altitudeBadge": "🏔️ 2.868m",
    "image": "assets/images/tour-samu.jpg",
    "price": "2.800.000đ/người",
    "priceNum": 2800000,
    "agencyPrice": "2.500.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Thứ 7 - Chủ Nhật hàng tuần",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "2 ngày 1 đêm",
    "location": "Trạm Tấu, Yên Bái",
    "altitude": "2.868m",
    "trekDistance": "Khoảng 14 km",
    "difficultyLevel": 3,
    "difficultyText": "Trung bình",
    "isFeatured": true,
    "reviews": 94,
    "shortSummary": "Lên đỉnh Phu Sa Phìn (2.868m) từ phía Hang Chú, xuyên rừng rêu nguyên sinh và xuống núi theo dải sống lưng khủng long giữa biển mây.",
    "routeMap": "Từ Hà Nội, xe đi đêm tới Trạm Tấu nghỉ homestay. Sáng hôm sau đi xe ôm từ chân núi tới điểm bắt đầu leo, trek lên chóp đỉnh Phu Sa Phìn rồi xuyên qua rừng rêu về lán nghỉ. Ngày cuối săn bình minh, biển mây và xuống núi theo đường sống lưng khủng long về Trạm Tấu.",
    "routeSteps": [
      "Hà Nội",
      "Trạm Tấu (homestay)",
      "Điểm leo phía Hang Chú",
      "Đỉnh Phu Sa Phìn (2.868m)",
      "Rừng rêu – Lán nghỉ",
      "Sống lưng khủng long"
    ],
    "historyStory": "Phu Sa Phìn cao 2.868m, nằm trên dãy núi giáp ranh Trạm Tấu (Yên Bái) và Bắc Yên (Sơn La). Cung trek nổi tiếng với rừng nguyên sinh rêu phong, cây cổ thụ hoang sơ và dải sống lưng khủng long chênh vênh giữa bốn bề mây núi.",
    "description": "Hành trình 2 ngày chinh phục Phu Sa Phìn: săn mây, ngủ lán giữa rừng rêu và đi trên sống lưng khủng long hùng vĩ. Cung trek thử thách vừa phải, phù hợp người có thể lực cơ bản.",
    "departureDates": [
      "01/11/2026",
      "08/11/2026",
      "15/11/2026",
      "22/11/2026"
    ],
    "highlights": [
      "Đỉnh Phu Sa Phìn 2.868m, săn mây đẹp, view núi rừng Tây Bắc hùng vĩ.",
      "Rừng nguyên sinh rêu phong, cây cổ thụ, không gian hoang sơ – huyền ảo.",
      "Xuống núi theo dải Sống lưng khủng long, đón bình minh và biển mây từ lán nghỉ."
    ],
    "itinerary": [
      {
        "day": "Ngày 0",
        "title": "Hà Nội – Trạm Tấu",
        "desc": "20h30 xe và hướng dẫn viên đón khách tại mặt đường Nguyễn Quốc Trị, sau đó đón tiếp tại 489 Hoàng Quốc Việt. Khoảng 02h00 tới Trạm Tấu, nghỉ homestay cộng đồng (khu nam, nữ riêng)."
      },
      {
        "day": "Ngày 1",
        "title": "Điểm trekking – Chóp đỉnh – Lán nghỉ",
        "desc": "06h30 vào chân núi, ăn sáng trên đường. 08h00 đi xe ôm tới điểm bắt đầu leo. 11h30 tới điểm nghỉ ăn trưa, sau đó leo lên chóp đỉnh và xuyên rừng rêu về lán. 16h00 – 17h00 tới lán nghỉ (tuỳ thể lực đoàn). 18h00 porter nấu lẩu, ăn tối và ngủ đêm tại lán."
      },
      {
        "day": "Ngày 2",
        "title": "Săn mây – Sống lưng khủng long – Hà Nội",
        "desc": "05h30 dậy săn bình minh và biển mây, 06h30 ăn sáng nhẹ, uống trà gừng. 07h00 xuống núi theo đường sống lưng khủng long. 11h30 về điểm xuất phát, 12h30 ăn trưa tại trung tâm Trạm Tấu. 14h00 lên xe, về tới Hà Nội khoảng 21h00 – 22h00."
      }
    ],
    "included": [
      "Xe khứ hồi Hà Nội – Phu Sa Phìn – Hà Nội",
      "Homestay tại Trạm Tấu và lán nghỉ trên núi",
      "Ăn uống theo chương trình (02 bữa sáng, 02 bữa trưa, 01 bữa tối)",
      "01 porter cho 3 khách",
      "Nước suối 02 chai 500ml/khách/ngày, đồ ăn nhẹ dọc đường",
      "Huy chương leo núi, gậy leo núi, đồ y tế cơ bản",
      "Hướng dẫn viên theo sát lịch trình, hỗ trợ quay phim – chụp ảnh",
      "Bảo hiểm du lịch 20.000.000đ/vụ/người"
    ],
    "preparation": [
      "Giày leo núi có gai bám chống trơn",
      "Áo ấm giữ nhiệt",
      "Đèn pin đeo đầu",
      "Găng tay trekking"
    ],
    "excluded": [
      "Xe ôm từ chân núi đến điểm bắt đầu leo",
      "Tắm nước nóng tại lán (đăng ký riêng 50.000đ/xô)"
    ]
  },
  {
    "id": 4,
    "code": "KQS01",
    "slug": "ky-quan-san",
    "title": "Kỳ Quan San – Đỉnh núi hùng vĩ",
    "category": "trekking",
    "subCategory": "trekking",
    "badge": "Top 4 Nóc nhà VN",
    "altitudeBadge": "🏔️ 3.046m",
    "image": "assets/images/tour-ky-quan-san.jpg",
    "price": "3.500.000đ/người",
    "priceNum": 3500000,
    "agencyPrice": "3.000.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Thứ 6 - Chủ Nhật hàng tuần",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "3 ngày 2 đêm",
    "location": "Bát Xát, Lào Cai",
    "altitude": "3.046m",
    "trekDistance": "Khoảng 28 – 30 km",
    "difficultyLevel": 4,
    "difficultyText": "Thử thách cao",
    "isFeatured": true,
    "reviews": 115,
    "shortSummary": "Ba ngày chinh phục Kỳ Quan San 3.046m: ngủ lán Đồi Muối 2.100m, đón bình minh biển mây, vượt sống lưng khủng long lên chóp inox.",
    "routeMap": "Xe giường nằm từ Hà Nội lên Sa Pa, xe trung chuyển qua Mường Hum vào bản Kỳ Quan San (xã Sàng Ma Sáo, Bát Xát). Trek qua ruộng bậc thang, nương ngô, vượt dốc Ba Giờ lên lán Đồi Muối 2.100m; ngày 2 vượt sống lưng khủng long và các vách đá có thang gỗ, dây trợ lực lên đỉnh 3.046m rồi về lán; ngày 3 xuống núi theo lối cũ.",
    "routeSteps": [
      "Hà Nội",
      "Sa Pa",
      "Bản Kỳ Quan San (Bát Xát)",
      "Lán Đồi Muối (2.100m)",
      "Sống lưng khủng long",
      "Đỉnh Kỳ Quan San (3.046m)"
    ],
    "historyStory": "Kỳ Quan San (thường gọi là Bạch Mộc Lương Tử) là đỉnh núi cao thứ 4 tại Việt Nam (3.046m). Tên gọi Kỳ Quan San theo tiếng địa phương nghĩa là 'ngọn núi kỳ vĩ'. Cung đường này được giới mê leo núi mệnh danh là cung đường săn bình minh và biển mây tráng lệ nhất Việt Nam.",
    "description": "Cung trekking huyền thoại thử thách thể lực và ý chí, đón bình minh rực đỏ trên sống lưng Đồi Muối và chạm tay vào đỉnh cao 3.046m.",
    "departureDates": [
      "15/11/2026",
      "22/11/2026",
      "29/11/2026",
      "06/12/2026"
    ],
    "highlights": [
      "Đón bình minh trên Đồi Muối, một trong những góc ngắm biển mây đẹp nhất vùng Tây Bắc.",
      "Vượt sống lưng khủng long: gờ núi đá hẹp, vực sâu hai bên, các vách đá có thang gỗ và dây trợ lực.",
      "Chạm chóp inox 3.046m, ngắm toàn cảnh dãy Hoàng Liên Sơn; mùa đẹp từ tháng 10 đến tháng 4."
    ],
    "itinerary": [
      {
        "day": "Ngày 0",
        "title": "Hà Nội – Sa Pa",
        "desc": "22h30 lên xe giường nằm (hoặc cabin riêng) từ Hà Nội đi Sa Pa / Lào Cai, nghỉ đêm trên xe."
      },
      {
        "day": "Ngày 1",
        "title": "Bản Kỳ Quan San – Lán Đồi Muối 2.100m",
        "desc": "05h30 tới Sa Pa, ăn sáng, gửi lại đồ không cần thiết. 06h30 xe trung chuyển qua Mường Hum vào bản Kỳ Quan San, gặp porter. 09h00 trek qua ruộng bậc thang, nương ngô, đồi thưa. 12h00 ăn trưa picnic. 13h00 vào rừng rậm, vượt dốc Ba Giờ và rừng trúc. 16h30 tới lán 2.100m, 17h30 lên đỉnh Đồi Muối ngắm hoàng hôn. 19h00 ăn tối do porter nấu."
      },
      {
        "day": "Ngày 2",
        "title": "Chinh phục đỉnh Kỳ Quan San 3.046m",
        "desc": "05h00 đón bình minh trên Đồi Muối, 06h30 ăn sáng. 07h00 lên đỉnh với ba lô nhỏ (hành lý lớn để ở lán): rừng trúc, rừng đỗ quyên cổ thụ, sống lưng khủng long, vách đá có thang gỗ và dây trợ lực. 11h30 chạm đỉnh 3.046m, ăn trưa nhẹ. 12h30 xuống theo lối cũ về lán. 18h30 tiệc nướng / lẩu lợn bản, ngủ lán đêm thứ hai."
      },
      {
        "day": "Ngày 3",
        "title": "Xuống núi – Tắm lá thuốc – Hà Nội",
        "desc": "06h30 ăn sáng, dọn rác. 07h30 xuống núi qua rừng và suối nhỏ, 12h30 về bản Kỳ Quan San ăn trưa. 14h00 xe về Sa Pa, 16h00 tắm lá thuốc người Dao đỏ. 19h00 ăn tối, tự do dạo phố núi. 22h00 xe giường nằm về Hà Nội, tới nơi rạng sáng hôm sau."
      }
    ],
    "included": [
      "Xe khứ hồi Hà Nội – Sa Pa và xe trung chuyển vào điểm leo",
      "Lán nghỉ đêm trên núi",
      "Leader / hướng dẫn viên nhiều kinh nghiệm, theo sát lịch trình, hỗ trợ quay phim – chụp ảnh",
      "Ăn uống theo chương trình (3 bữa sáng, 3 bữa trưa, 3 bữa tối)",
      "1 porter mang đồ cho 3 khách, mỗi khách gửi 5kg",
      "Nước suối 2 chai 500ml/khách/ngày",
      "Gậy leo núi, đồ y tế cơ bản, đồ ăn nhẹ dọc đường",
      "Tắm lá thuốc bản địa",
      "Bảo hiểm du lịch 20.000.000đ/vụ/người"
    ],
    "excluded": [
      "Đồ uống trong các bữa ăn, trong khách sạn và chi phí cá nhân khác"
    ],
    "preparation": [
      "Giày trekking chuyên dụng bám đá",
      "Áo ấm lông vũ, áo gió chống nước",
      "Bó gối, tất dài, găng tay bám",
      "CCCD/Hộ chiếu bản gốc"
    ]
  },
  {
    "id": 5,
    "code": "TCN01",
    "slug": "ta-chi-nhu",
    "title": "Tà Chì Nhù – Mùa Hoa Chi Pâu (2.979m)",
    "category": "trekking",
    "subCategory": "trekking",
    "badge": "Mùa hoa Chi Pâu",
    "altitudeBadge": "Đỉnh 2.979m",
    "image": "assets/images/tour-ta-chi-nhu.jpg",
    "price": "2.800.000đ/người",
    "priceNum": 2800000,
    "agencyPrice": "2.500.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Thứ 7 - Chủ Nhật hàng tuần",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "2 ngày 1 đêm",
    "location": "Trạm Tấu, Yên Bái",
    "altitude": "2.979m",
    "trekDistance": "Khoảng 16 km",
    "difficultyLevel": 3,
    "difficultyText": "Trung bình - Thử thách",
    "isFeatured": false,
    "reviews": 142,
    "shortSummary": "Chinh phục đỉnh Tà Chì Nhù 2.979m – ngọn núi của gió, mây và đồi hoa tím Chi Pâu bạt ngàn.",
    "routeMap": "Xe đêm từ Hà Nội lên Trạm Tấu (Yên Bái), nghỉ homestay. Sáng vào Mỏ Chì bắt đầu trek khoảng 7 – 8 km xuyên rừng lên lán, sáng hôm sau lên đỉnh 2.979m đón bình minh rồi xuống núi theo cung cũ.",
    "routeSteps": [
      "Hà Nội",
      "Trạm Tấu (homestay)",
      "Mỏ Chì",
      "Lán nghỉ Tà Chì Nhù",
      "Đỉnh Tà Chì Nhù (2.979m)"
    ],
    "historyStory": "Tà Chì Nhù (còn gọi là Phu Song Sung) cao 2.979m, là đỉnh núi cao thứ 7 tại Việt Nam. Nơi đây được ví như 'vương quốc mây và hoa' nhờ không gian lộng gió và những triền đồi hoa Chi Pâu tím ngắt nở rộ vào mùa thu đông.",
    "description": "Chiêm ngưỡng đồi hoa tím Chi Pâu nở bạt ngàn khắp các sườn núi và đón hoàng hôn biển mây ngoạn mục bậc nhất miền Bắc.",
    "departureDates": [
      "22/11/2026",
      "29/11/2026",
      "06/12/2026",
      "13/12/2026"
    ],
    "highlights": [
      "Chinh phục Tà Chì Nhù 2.979m, một trong 10 đỉnh núi cao nhất Việt Nam.",
      "Cung trek thoáng, nhiều biển mây, đẹp nhất mùa thu và mùa xuân; mùa thu có đồi hoa Chi Pâu tím.",
      "Ngủ lán trên núi, ngắm hoàng hôn và sao đêm; hợp người có thể lực trung bình khá trở lên."
    ],
    "itinerary": [
      {
        "day": "Ngày 0",
        "title": "Hà Nội – Trạm Tấu",
        "desc": "18h30 – 19h00 xe và hướng dẫn viên đón khách tại mặt đường Nguyễn Quốc Trị, sau đó đón tại 489 Hoàng Quốc Việt."
      },
      {
        "day": "Ngày 1",
        "title": "Mỏ Chì – Lán nghỉ (trek ~7 – 8 km)",
        "desc": "02h00 – 03h00 tới Trạm Tấu, nghỉ homestay. 06h00 ăn sáng. 07h30 vào Mỏ Chì, điểm bắt đầu trek. 08h00 – 12h00 trekking xuyên rừng, nghỉ dọc đường; 12h00 ăn trưa picnic. 13h00 – 16h30 tiếp tục lên lán, ngắm hoàng hôn, biển mây. 18h00 ăn tối do porter nấu, tối ngắm sao, ngủ lán."
      },
      {
        "day": "Ngày 2",
        "title": "Đỉnh Tà Chì Nhù 2.979m – Hà Nội",
        "desc": "04h00 dậy, 04h30 ăn sáng nhẹ. 05h00 – 07h00 lên đỉnh săn mây, đón bình minh, check-in cột mốc. 07h00 – 08h30 về lán thu dọn đồ. 09h00 – 13h30 xuống núi theo cung cũ, ăn trưa ở chân núi. 15h30 lên xe, 22h00 – 23h00 về tới Hà Nội."
      }
    ],
    "included": [
      "Xe khứ hồi Hà Nội – Trạm Tấu",
      "Lán nghỉ đêm trên núi Tà Chì Nhù",
      "Leader / hướng dẫn viên nhiều kinh nghiệm, theo sát lịch trình, hỗ trợ quay phim – chụp ảnh",
      "Ăn uống theo chương trình (2 bữa sáng, 2 bữa trưa, 1 bữa tối)",
      "1 porter mang đồ cho 3 khách, mỗi khách gửi 5kg",
      "Nước suối 2 chai 500ml/khách/ngày",
      "Gậy leo núi, đồ y tế cơ bản, đồ ăn nhẹ dọc đường",
      "Huy chương leo núi",
      "Bảo hiểm du lịch 20.000.000đ/vụ/người"
    ],
    "preparation": [
      "Giày trekking bám tốt",
      "Áo gió chống gió mạnh",
      "Mũ tai bèo, kính râm",
      "CCCD bản gốc"
    ]
  },
  {
    "id": 6,
    "code": "LT01",
    "slug": "lao-than",
    "title": "Lảo Thẩn – Nóc nhà Y Tý (2.860m)",
    "category": "trekking",
    "subCategory": "trekking",
    "badge": "Săn mây Y Tý",
    "altitudeBadge": "Đỉnh 2.860m",
    "image": "assets/images/tour-y-ty.jpg",
    "price": "3.000.000đ/người",
    "priceNum": 3000000,
    "agencyPrice": "2.700.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Thứ 7 - Chủ Nhật hàng tuần",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "2 ngày 1 đêm",
    "location": "Bát Xát, Lào Cai",
    "altitude": "2.860m",
    "trekDistance": "Khoảng 16 km",
    "difficultyLevel": 2,
    "difficultyText": "Nhẹ - Trung bình (Rất dễ đi)",
    "isFeatured": false,
    "reviews": 110,
    "shortSummary": "Cung trekking dễ – trung bình lên Lảo Thẩn, ngủ lán ngắm hoàng hôn, sao đêm và đón bình minh biển mây trên \"nóc nhà Y Tý\".",
    "routeMap": "Xe giường nằm từ Hà Nội lên Sa Pa, xe trung chuyển vào chân núi Lảo Thẩn (Y Tý, Bát Xát). Trek buổi chiều lên lán, rạng sáng lên đỉnh 2.860m đón bình minh rồi xuống núi theo cung cũ.",
    "routeSteps": [
      "Hà Nội",
      "Sa Pa",
      "Y Tý",
      "Lán nghỉ",
      "Đỉnh Lảo Thẩn (2.860m)"
    ],
    "historyStory": "Lảo Thẩn cao 2.860m được xem là 'nóc nhà của vùng đất sương mù Y Tý'. Địa hình cung này thoai thoải, đường mòn rõ ràng nên là lựa chọn số 1 cho người mới bắt đầu bước chân vào bộ môn trekking leo núi.",
    "description": "Cung trekking nhẹ nhàng, lãng mạn với biển mây tràn thung lũng, hoàng hôn rực rỡ và sao trời ngút ngàn đêm trên núi.",
    "departureDates": [
      "01/11/2026",
      "08/11/2026",
      "15/11/2026",
      "22/11/2026"
    ],
    "highlights": [
      "Đón bình minh và săn mây trên đỉnh Lảo Thẩn 2.860m – \"nóc nhà Y Tý\".",
      "Ngủ lán trên núi: biển mây, hoàng hôn, sao đêm trọn vẹn.",
      "Cung dễ – trung bình, hợp người mới lần đầu leo núi; xuống núi tắm lá thuốc người Dao, ăn lẩu cá tầm."
    ],
    "itinerary": [
      {
        "day": "Ngày 0",
        "title": "Hà Nội – Sa Pa",
        "desc": "21h30 xe và hướng dẫn viên đón khách tại điểm hẹn, đi Sa Pa – Lào Cai, nghỉ đêm trên xe."
      },
      {
        "day": "Ngày 1",
        "title": "Chân núi Lảo Thẩn – Lán nghỉ",
        "desc": "05h00 tới Sa Pa, ăn sáng. 07h00 – 10h00 vào chân núi. 11h00 – 12h00 ăn trưa tại homestay Y Tý. 13h00 bắt đầu trek, 15h30 – 16h30 tới lán (tuỳ thể lực và thời tiết), ngắm hoàng hôn, săn mây. 18h00 ăn tối, ngủ lán."
      },
      {
        "day": "Ngày 2",
        "title": "Đỉnh Lảo Thẩn 2.860m – Hà Nội",
        "desc": "04h00 dậy, 04h30 ăn sáng nhẹ. 05h00 lên đỉnh đón bình minh. 07h30 về lán thu dọn, 09h00 xuống núi theo cung cũ, 12h30 – 13h30 tới chân núi ăn trưa. 15h00 về Sa Pa, 17h00 – 21h00 tắm lá thuốc người Dao, ăn lẩu cá tầm. 22h00 lên xe về Hà Nội."
      }
    ],
    "included": [
      "Xe giường nằm khứ hồi Hà Nội – Sa Pa và xe trung chuyển vào điểm trekking",
      "Lán nghỉ đêm trên núi",
      "Ăn uống theo chương trình (2 bữa sáng, 2 bữa trưa, 2 bữa tối)",
      "1 porter mang đồ cho 3 khách",
      "Nước suối theo hành trình",
      "Gậy trekking, đồ y tế cơ bản, đồ ăn nhẹ",
      "Hướng dẫn viên theo đoàn suốt tuyến",
      "Huy chương chinh phục đỉnh Lảo Thẩn",
      "Tắm lá thuốc người Dao",
      "Bảo hiểm du lịch 20.000.000đ/vụ/người"
    ],
    "excluded": [
      "Chi phí cá nhân, đồ uống ngoài chương trình",
      "Tiền tip porter và hướng dẫn viên (không bắt buộc)"
    ],
    "preparation": [
      "Giày thể thao êm chân",
      "Áo ấm, khăn quàng",
      "CCCD bản gốc"
    ]
  },
  {
    "id": 7,
    "code": "LC01",
    "slug": "lung-cung",
    "title": "Lùng Cúng – Cung đường đỗ quyên Tú Lệ (2.913m)",
    "category": "trekking",
    "subCategory": "trekking",
    "badge": "Đỉnh 2.913m",
    "altitudeBadge": "Đỉnh 2.913m",
    "image": "assets/images/tour-lung-cung.jpg",
    "price": "2.800.000đ/người",
    "priceNum": 2800000,
    "agencyPrice": "2.500.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Thứ 7 - Chủ Nhật hàng tuần",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "2 ngày 2 đêm",
    "location": "Mù Cang Chải, Yên Bái",
    "altitude": "2.913m",
    "trekDistance": "Khoảng 18 km",
    "difficultyLevel": 3,
    "difficultyText": "Trung bình",
    "isFeatured": false,
    "reviews": 88,
    "shortSummary": "Chinh phục ngọn núi bí ẩn của người Thái bản Tu San, đón gió trên bãi cỏ bạt ngàn tại đỉnh Lùng Cúng 2.913m.",
    "routeMap": "Xe đêm từ Hà Nội lên Tú Lệ, nghỉ homestay. Sáng xe và xe ôm đưa vào điểm leo bản Tu San, trek khoảng 7 – 8 km xuyên rừng lên lán; rạng sáng hôm sau lên đỉnh 2.913m đón bình minh rồi xuống núi.",
    "routeSteps": [
      "Hà Nội",
      "Tú Lệ (homestay)",
      "Bản Tu San",
      "Lán nghỉ",
      "Đỉnh Lùng Cúng (2.913m)"
    ],
    "historyStory": "Lùng Cúng được đặt tên theo bản làng hẻo lánh dưới chân núi. Đỉnh núi cao 2.913m với thảo nguyên cỏ bằng phẳng trên đỉnh, mang lại tầm nhìn bao quát toàn bộ thung lũng Mù Cang Chải và ruộng bậc thang kỳ vĩ.",
    "description": "Hành trình hai ngày ở Tú Lệ: trek xuyên rừng lên lán, ngắm hoàng hôn biển mây, rạng sáng lên đỉnh Lùng Cúng 2.913m đón bình minh.",
    "departureDates": [
      "01/11/2026",
      "08/11/2026",
      "15/11/2026",
      "22/11/2026"
    ],
    "highlights": [
      "Đứng trên đỉnh Lùng Cúng 2.913m săn biển mây, đón bình minh.",
      "Trek khoảng 7 – 8 km xuyên rừng, ngủ lán ngắm hoàng hôn biển mây.",
      "Nhận huy chương chinh phục Lùng Cúng ngay trên đỉnh."
    ],
    "itinerary": [
      {
        "day": "Ngày 0",
        "title": "Hà Nội – Tú Lệ",
        "desc": "18h30 – 19h00 xe và hướng dẫn viên đón khách tại mặt đường Nguyễn Quốc Trị, sau đó đón tại 489 Hoàng Quốc Việt."
      },
      {
        "day": "Ngày 1",
        "title": "Bản Tu San – Lán nghỉ (trek ~7 – 8 km)",
        "desc": "02h00 – 03h00 tới nơi, nghỉ homestay. 06h00 ăn sáng, 06h45 phổ biến an toàn, chia porter. 07h00 xe và xe ôm vào điểm leo. 08h00 – 12h00 trekking xuyên rừng; 12h00 ăn trưa picnic. 13h00 – 16h30 tiếp tục lên lán, ngắm hoàng hôn, biển mây. 18h00 ăn tối do porter nấu, 21h00 ngủ lán."
      },
      {
        "day": "Ngày 2",
        "title": "Đỉnh Lùng Cúng 2.913m – Hà Nội",
        "desc": "04h00 dậy, ăn sáng nhẹ (mì/cháo, trà gừng, cà phê). 05h00 lên đỉnh, 06h30 – 07h00 chạm đỉnh 2.913m săn mây, đón bình minh, nhận huy chương. 07h30 xuống núi, 09h00 về lán thu dọn. 12h00 xuống chân núi, 14h30 – 15h30 tới điểm xe đón, về homestay tắm rửa. 17h00 ăn tối ở Tú Lệ, 18h00 lên xe, 23h30 – 00h30 về Hà Nội."
      }
    ],
    "included": [
      "Xe khứ hồi Hà Nội – Tú Lệ",
      "Lán nghỉ đêm trên núi",
      "Leader / hướng dẫn viên nhiều kinh nghiệm, theo sát lịch trình, hỗ trợ quay phim – chụp ảnh",
      "Ăn uống theo chương trình (2 bữa sáng, 2 bữa trưa, 1 bữa tối)",
      "1 porter mang đồ cho 3 khách, mỗi khách gửi 5kg",
      "Nước suối 2 chai 500ml/khách/ngày",
      "Gậy leo núi, đồ y tế cơ bản, đồ ăn nhẹ dọc đường",
      "Huy chương leo núi",
      "Bảo hiểm du lịch 20.000.000đ/vụ/người"
    ],
    "preparation": [
      "Giày leo núi có gai",
      "Áo gió giữ ấm",
      "CCCD bản gốc"
    ]
  },
  {
    "id": 8,
    "code": "NCS01",
    "slug": "nhiu-co-san",
    "title": "Nhìu Cồ San – Thác Ong Chúa (2.965m)",
    "category": "trekking",
    "subCategory": "trekking",
    "badge": "Đỉnh 2.965m",
    "altitudeBadge": "Đỉnh 2.965m",
    "image": "assets/images/tour-nhiu-co-san.jpg",
    "price": "2.800.000đ/người",
    "priceNum": 2800000,
    "agencyPrice": "2.700.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Thứ 7 - Chủ Nhật hàng tuần",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "2 ngày 2 đêm",
    "location": "Bát Xát, Lào Cai",
    "altitude": "2.965m",
    "trekDistance": "Khoảng 16 km",
    "difficultyLevel": 3,
    "difficultyText": "Trung bình",
    "isFeatured": false,
    "reviews": 76,
    "shortSummary": "Chinh phục đỉnh núi Sừng Trâu hoang dã, chiêm ngưỡng Thác Ong Chúa tuyệt mỹ và rừng thảo quả ngát hương.",
    "routeMap": "Xe giường nằm từ Hà Nội lên Sa Pa, xe trung chuyển vào chân núi Nhìu Cồ San (Bát Xát). Porter dẫn đoàn tới thác Ong Chúa ăn trưa, chiều trek lên lán; rạng sáng lên đỉnh 2.965m đón bình minh rồi xuống núi.",
    "routeSteps": [
      "Hà Nội",
      "Sapa",
      "Bản Nhìu Cồ San",
      "Thác Ong Chúa",
      "Lán nghỉ",
      "Đỉnh Nhìu Cồ San (2.965m)"
    ],
    "historyStory": "Nhìu Cồ San theo tiếng người H’Mông có nghĩa là 'núi ba sừng trâu'. Với độ cao 2.965m (top 9 ngọn núi cao nhất Việt Nam), nơi đây còn lưu giữ con đường đá cổ Pavi thời Pháp thuộc chạy xuyên qua đại ngàn.",
    "description": "Cung leo núi giàu trải nghiệm thiên nhiên với thác nước tuyệt đẹp, khu rừng nguyên sinh rêu phong và đỉnh cao lộng gió.",
    "departureDates": [
      "01/11/2026",
      "08/11/2026",
      "15/11/2026",
      "22/11/2026"
    ],
    "highlights": [
      "Chiêm ngưỡng Thác Ong Chúa hùng vĩ tuôn dòng nước mát lạnh giữa vách đá dựng đứng.",
      "Check-in chóp inox 2.965m ngắm trọn vẹn dải Hoàng Liên Sơn mờ ảo trong mây.",
      "Tắm lá thuốc người Dao đỏ tại Sapa hồi phục sức khỏe sau chuyến đi."
    ],
    "itinerary": [
      {
        "day": "Ngày 0",
        "title": "Hà Nội – Lào Cai",
        "desc": "21h30 xe và hướng dẫn viên đón khách tại điểm hẹn, đi Lào Cai, nghỉ đêm trên xe."
      },
      {
        "day": "Ngày 1",
        "title": "Thác Ong Chúa – Lán nghỉ",
        "desc": "04h00 tới Sa Pa, ăn sáng. 04h00 – 07h00 vào chân núi Nhìu Cồ San. 08h00 – 11h00 porter đón đoàn, dẫn tới thác Ong Chúa ăn trưa. 13h00 bắt đầu trek lên đỉnh, 15h30 – 16h30 tới lán (tuỳ thể lực và thời tiết), ngắm hoàng hôn, săn mây. 18h00 ăn tối, ngủ lán."
      },
      {
        "day": "Ngày 2",
        "title": "Đỉnh Nhìu Cồ San 2.965m – Hà Nội",
        "desc": "04h00 dậy, 04h30 ăn sáng nhẹ. 05h00 lên đỉnh đón bình minh, săn mây. 08h30 – 12h00 về lán thu dọn, ăn trưa, nghỉ ngơi rồi xuống núi. 15h00 về Lào Cai, 17h00 lên xe về Hà Nội."
      }
    ],
    "included": [
      "Xe giường nằm khứ hồi Hà Nội – Lào Cai và xe trung chuyển vào điểm trekking",
      "Lán nghỉ đêm trên núi",
      "Ăn uống theo chương trình (2 bữa sáng, 2 bữa trưa, 2 bữa tối)",
      "1 porter mang đồ cho 3 khách",
      "Nước suối theo hành trình",
      "Gậy trekking, đồ y tế cơ bản, đồ ăn nhẹ",
      "Hướng dẫn viên theo đoàn suốt tuyến",
      "Huy chương chinh phục đỉnh Nhìu Cồ San",
      "Tắm lá thuốc người Dao",
      "Bảo hiểm du lịch 20.000.000đ/vụ/người"
    ],
    "excluded": [
      "Chi phí cá nhân, đồ uống ngoài chương trình",
      "Tiền tip porter và hướng dẫn viên (không bắt buộc)"
    ],
    "preparation": [
      "Giày trekking chống trơn",
      "Áo ấm, tất dài",
      "CCCD bản gốc"
    ]
  },
  {
    "id": 9,
    "code": "FSP",
    "slug": "fansipan",
    "title": "Fansipan – Chinh phục Nóc nhà Đông Dương (3.143m)",
    "category": "trekking",
    "subCategory": "trekking",
    "badge": "Nóc nhà Đông Dương",
    "altitudeBadge": "Đỉnh 3.143m",
    "image": "assets/images/tour-fansipan.jpg",
    "price": "3.000.000đ/người",
    "priceNum": 3000000,
    "agencyPrice": "2.700.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Thứ 7 - Chủ Nhật hàng tuần",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "2 ngày 1 đêm",
    "location": "Sapa, Lào Cai",
    "altitude": "3.143m",
    "trekDistance": "Khoảng 24 km",
    "difficultyLevel": 4,
    "difficultyText": "Thử thách thể lực",
    "isFeatured": false,
    "reviews": 160,
    "shortSummary": "Hành trình tự thân leo bộ chinh phục đỉnh Fansipan 3.143m kiêu hãnh – cột mốc lịch sử của mọi trekker Việt Nam.",
    "routeMap": "Từ Hà Nội lên thị xã Sapa. Xuất phát từ Trạm Tôn (1.900m), men theo rừng trúc và khe suối lên lán 2.800m nghỉ đêm, sáng sớm vượt dốc đá dựng đứng chạm chóp inox 3.143m.",
    "routeSteps": [
      "Hà Nội",
      "Sapa",
      "Trạm Tôn (1.900m)",
      "Lán 2.800m",
      "Đỉnh Fansipan (3.143m)"
    ],
    "historyStory": "Fansipan cao 3.143m là ngọn núi cao nhất ba nước Việt Nam – Lào – Campuchia, được xưng tụng là 'Nóc nhà Đông Dương'. Chinh phục Fansipan bằng chính đôi chân mình trên cung đường Trạm Tôn là niềm tự hào của hàng ngàn bạn trẻ đam mê phiêu lưu.",
    "description": "Cung trekking kinh điển vượt qua giới hạn bản thân, chiêm ngưỡng quần thể tâm linh kỳ vĩ trên đỉnh mây ngàn.",
    "departureDates": [
      "01/11/2026",
      "08/11/2026",
      "15/11/2026",
      "22/11/2026"
    ],
    "highlights": [
      "Tự hào chạm tay vào chóp inox 3.143m – Nóc nhà Đông Dương bằng chính sức lực của mình.",
      "Chiêm ngưỡng biển mây bao la và Đại tượng Phật A Di Đà sừng sững giữa trời xanh.",
      "Nhận giấy chứng nhận và huy chương chinh phục Fansipan độc quyền từ Đi Cùng Gió."
    ],
    "itinerary": [
      {
        "day": "Ngày 0",
        "title": "Hà Nội – Sapa",
        "desc": "21:30 xe giường nằm chất lượng cao đón tại Hà Nội đi Sapa."
      },
      {
        "day": "Ngày 1",
        "title": "Trạm Tôn – Lán 2.800m",
        "desc": "Khởi hành từ Trạm Tôn, băng qua rừng trúc và suối đá. Đến lán 2.800m nghỉ đêm, ngắm bầu trời sao rực rỡ."
      },
      {
        "day": "Ngày 2",
        "title": "Chạm đỉnh Fansipan 3.143m – Hà Nội",
        "desc": "06:00 đón bình minh trên Nóc nhà Đông Dương. Xuống núi Trạm Tôn, tắm lá thuốc Dao đỏ và về Hà Nội."
      }
    ],
    "included": [
      "Xe giường nằm khứ hồi Hà Nội – Sapa",
      "Giấy phép leo núi Fansipan của Vườn Quốc Gia Hoàng Liên",
      "Lán ngủ 2.800m có chăn ấm, túi ngủ",
      "Leader & Porter bản địa dày dạn kinh nghiệm",
      "Huy chương gỗ độc quyền Đi Cùng Gió",
      "Bảo hiểm du lịch 100.000.000đ/người"
    ],
    "preparation": [
      "Giày trekking chuyên dụng bám dốc",
      "Áo gió chống mưa tuyết",
      "Găng tay, tất dài",
      "CCCD bản gốc"
    ]
  },
  {
    "id": 10,
    "code": "NV01",
    "slug": "ngoa-van",
    "title": "Ngọa Vân – Thánh địa Trúc Lâm Yên Tử",
    "category": "spiritual",
    "subCategory": "trekking",
    "badge": "Tâm linh Trúc Lâm",
    "altitudeBadge": "Độ cao 800m",
    "image": "assets/images/yen-tu-1.jpg",
    "price": "650.000đ/người",
    "priceNum": 650000,
    "agencyPrice": "600.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Thứ 7 - Chủ Nhật hàng tuần",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "Trong ngày",
    "location": "Đông Triều, Quảng Ninh",
    "altitude": "800m",
    "trekDistance": "Khoảng 8 km",
    "difficultyLevel": 2,
    "difficultyText": "Nhẹ nhàng",
    "isFeatured": false,
    "reviews": 65,
    "shortSummary": "Hành hương về am thiêng Ngọa Vân – nơi Phật hoàng Trần Nhân Tông hóa Phật và nhập Niết bàn.",
    "routeMap": "Từ Hà Nội đi Đông Triều (Quảng Ninh). Trekking theo đường mòn rừng trúc và suối, qua các đền, am, chùa cổ lên Am Ngọa Vân; buổi chiều check-in bãi đá trồng rồi xuống núi theo hướng thác Bò Đái.",
    "routeSteps": [
      "Hà Nội",
      "Đông Triều",
      "Rừng trúc – suối",
      "Am Ngọa Vân",
      "Bãi đá trồng",
      "Thác Bò Đái"
    ],
    "historyStory": "Am Ngọa Vân nằm trên ngọn núi Bảo Đài thuộc dãy cánh cung Đông Triều. Đây là thánh địa tối thượng của Phật giáo Trúc Lâm, nơi Phật hoàng Trần Nhân Tông tu hành những năm tháng cuối đời và viên tịch hóa Phật vào ngày 1 tháng 11 năm Mậu Thân (1308).",
    "description": "Cung hành hương thanh tịnh theo đường mòn rừng trúc và suối mát, qua đền, am, chùa cổ lên Am Ngọa Vân giữa núi rừng Đông Triều.",
    "departureDates": [
      "01/11/2026",
      "08/11/2026",
      "15/11/2026",
      "22/11/2026"
    ],
    "highlights": [
      "Chiêm bái Am Ngọa Vân, thánh địa gắn với Phật hoàng Trần Nhân Tông.",
      "Đi đường mòn rừng trúc, suối mát, qua các đền, am, chùa cổ.",
      "Check-in bãi đá trồng Ngọa Vân giữa đồng cỏ và những tảng đá lớn."
    ],
    "itinerary": [
      {
        "day": "05:00",
        "title": "Hà Nội – Ngọa Vân",
        "desc": "Xe và hướng dẫn viên đón khách tại 55 Nguyễn Quốc Trị và 489 Hoàng Quốc Việt, đi Ngọa Vân. Dừng nghỉ, ăn sáng tự do trên đường."
      },
      {
        "day": "08:00",
        "title": "Đến Ngọa Vân",
        "desc": "Khởi động, nghe phổ biến hành trình."
      },
      {
        "day": "08:30",
        "title": "Trekking Ngọa Vân",
        "desc": "Leo theo đường mòn rừng trúc và những con suối, đi qua các điểm tâm linh: đền, am, chùa cổ."
      },
      {
        "day": "11:30",
        "title": "Am Ngọa Vân",
        "desc": "Dâng hương, tham quan Am Ngọa Vân. Ăn trưa nhẹ, nghỉ ngơi trên núi."
      },
      {
        "day": "14:00",
        "title": "Bãi đá trồng",
        "desc": "Check-in bãi đá trồng Ngọa Vân với đồng cỏ và những tảng đá lớn."
      },
      {
        "day": "16:30",
        "title": "Xuống núi – về Hà Nội",
        "desc": "Đi về theo hướng thác Bò Đái. 18:00 lên xe, 20:30 – 21:00 về tới điểm đón ban đầu."
      }
    ],
    "included": [
      "Xe ghế ngồi khứ hồi Hà Nội – Ngọa Vân",
      "Leader nhiều kinh nghiệm, 8 – 10 khách có 1 porter",
      "Nước suối 1 chai 500ml/khách",
      "Bữa trưa nhẹ trên núi",
      "Huy chương leo núi bằng gỗ",
      "Gậy leo núi, đồ y tế cơ bản",
      "Bảo hiểm du lịch 20.000.000đ/vụ/người"
    ],
    "preparation": [
      "Trang phục lịch sự kín đáo",
      "Giày thể thao bám tốt",
      "CCCD bản gốc"
    ]
  },
  {
    "id": 11,
    "code": "TĐ01",
    "slug": "nui-thanh-dang-ba-vang",
    "title": "Núi Thanh Đằng – Ba Vàng An Nhiên",
    "category": "spiritual",
    "subCategory": "near_hanoi",
    "badge": "Hành hương an lạc",
    "altitudeBadge": "Độ cao 450m",
    "image": "assets/images/yen-tu-3.jpg",
    "price": "500.000đ/người",
    "priceNum": 500000,
    "agencyPrice": "450.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Thứ 7 - Chủ Nhật hàng tuần",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "Trong ngày",
    "location": "Uông Bí, Quảng Ninh",
    "altitude": "450m",
    "trekDistance": "Khoảng 3 km",
    "difficultyLevel": 1,
    "difficultyText": "Rất nhẹ nhàng",
    "isFeatured": false,
    "reviews": 52,
    "shortSummary": "Thăm chùa Ba Vàng rồi trekking khoảng 3 km lên núi Thanh Đằng, ngắm toàn cảnh Uông Bí và hoàng hôn.",
    "routeMap": "Từ Hà Nội đi Uông Bí (Quảng Ninh). Đoàn thăm chùa Ba Vàng, sau đó trekking khoảng 3 km qua đồi thông lên núi Thanh Đằng, check-in mốc đỉnh đón hoàng hôn rồi xuống núi.",
    "routeSteps": [
      "Hà Nội",
      "Chùa Ba Vàng",
      "Đồi thông",
      "Núi Thanh Đằng",
      "Mốc đỉnh – hoàng hôn"
    ],
    "historyStory": "Núi Thanh Đằng tọa lạc tại vị trí phong thủy đắc địa 'tiền hữu ngoạn thủy, hậu hữu ỷ sơn'. Đây là vùng đất tâm linh thanh bình nằm kề bên quần thể di tích danh thắng Yên Tử.",
    "description": "Chuyến đi trong ngày nhẹ nhàng phù hợp mọi lứa tuổi, kết hợp rèn luyện sức khỏe và hành hương thanh tịnh.",
    "departureDates": [
      "01/11/2026",
      "08/11/2026",
      "15/11/2026",
      "22/11/2026"
    ],
    "highlights": [
      "Tham quan chùa Ba Vàng, một trong những ngôi chùa lớn và đẹp ở Việt Nam.",
      "Cung đường khoảng 3 km qua đồi thông xanh mát, ngắm toàn cảnh thành phố Uông Bí.",
      "Check-in mốc đỉnh Thanh Đằng đón hoàng hôn, phù hợp người mới bắt đầu."
    ],
    "itinerary": [
      {
        "day": "09:00",
        "title": "Hà Nội – Chùa Ba Vàng",
        "desc": "Xe và hướng dẫn viên đón khách tại 55 Nguyễn Quốc Trị và 489 Hoàng Quốc Việt, đi chùa Ba Vàng (Uông Bí). Dừng nghỉ và ăn trưa tại điểm dừng chân trên đường."
      },
      {
        "day": "12:30",
        "title": "Thăm chùa Ba Vàng",
        "desc": "Nghỉ ngơi, tham quan chùa Ba Vàng."
      },
      {
        "day": "13:30",
        "title": "Trekking núi Thanh Đằng",
        "desc": "Đi khoảng 3 km qua đồi thông, check-in mốc đỉnh và đón hoàng hôn."
      },
      {
        "day": "17:00",
        "title": "Xuống núi",
        "desc": "Xuống núi theo lộ trình an toàn về điểm tập kết, vệ sinh cá nhân, nghỉ ngơi."
      },
      {
        "day": "18:30",
        "title": "Về Hà Nội",
        "desc": "Lên xe về Hà Nội, khoảng 21:00 về tới điểm đón ban đầu."
      }
    ],
    "included": [
      "Xe ghế ngồi khứ hồi Hà Nội – Thanh Đằng",
      "Leader nhiều kinh nghiệm, 8 – 10 khách có 1 porter",
      "Nước suối 1 chai 500ml/khách",
      "Huy chương leo núi bằng gỗ",
      "Gậy leo núi, đồ y tế cơ bản",
      "Bảo hiểm du lịch 20.000.000đ/vụ/người"
    ],
    "preparation": [
      "Trang phục lịch sự khi vào chùa",
      "Giày thể thao bám tốt",
      "Đèn pin hoặc điện thoại (xuống núi lúc chạng vạng)"
    ],
    "excluded": [
      "Bữa trưa tại điểm dừng chân trên đường"
    ]
  },
  {
    "id": 12,
    "code": "TĐPH",
    "slug": "thanh-dang-doi-co-chay",
    "title": "Thành Đẳng + Đồi Cỏ Cháy Phượng Hoàng",
    "category": "spiritual",
    "subCategory": "experience",
    "badge": "Tâm linh & Cỏ cháy",
    "altitudeBadge": "Độ cao 500m",
    "image": "assets/images/tour-chua-huong.jpg",
    "price": "750.000đ/người",
    "priceNum": 750000,
    "agencyPrice": "700.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Thứ 7 - Chủ Nhật hàng tuần",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "Trong ngày",
    "location": "Uông Bí, Quảng Ninh",
    "altitude": "500m",
    "trekDistance": "Khoảng 8 km",
    "difficultyLevel": 2,
    "difficultyText": "Nhẹ nhàng",
    "isFeatured": false,
    "reviews": 48,
    "shortSummary": "Hành trình kết hợp chiêm bái tâm linh Thành Đẳng và check-in đồi cỏ cháy Phượng Hoàng đẹp như thảo nguyên Mông Cổ.",
    "routeMap": "Từ Hà Nội đi Uông Bí. Buổi sáng thăm chùa Ba Vàng và trekking núi Thành Đẳng, ăn trưa ở nhà hàng, buổi chiều trekking đỉnh Phượng Hoàng, check-in đồi cỏ cháy và ngắm hoàng hôn.",
    "routeSteps": [
      "Hà Nội",
      "Chùa Ba Vàng",
      "Núi Thành Đẳng",
      "Đỉnh Phượng Hoàng",
      "Đồi cỏ cháy"
    ],
    "historyStory": "Đồi Phượng Hoàng được mệnh danh là 'thảo nguyên Đà Lạt thu nhỏ' của Quảng Ninh. Mùa thu đông, những triền cỏ chuyển sang màu vàng cháy thơ mộng tạo nên khung cảnh lãng mạn vô cùng cuốn hút.",
    "description": "Chuyến trekking check-in sống ảo cực đẹp kết hợp viếng cảnh chùa thanh tịnh trong một ngày cuối tuần.",
    "departureDates": [
      "01/11/2026",
      "08/11/2026",
      "15/11/2026",
      "22/11/2026"
    ],
    "highlights": [
      "Check-in đồi cỏ cháy Phượng Hoàng ngút ngàn đẹp ngỡ ngàng.",
      "Hành hương chiêm bái cầu bình an, may mắn cho gia đình.",
      "Chụp những bức ảnh kỷ niệm tuyệt đẹp giữa thảo nguyên mộng mơ."
    ],
    "itinerary": [
      {
        "day": "06:00",
        "title": "Hà Nội – Chùa Ba Vàng",
        "desc": "Xe và hướng dẫn viên đón khách tại 55 Nguyễn Quốc Trị và 489 Hoàng Quốc Việt, đi chùa Ba Vàng. Dừng nghỉ, ăn sáng tại điểm dừng chân."
      },
      {
        "day": "08:30",
        "title": "Thăm chùa Ba Vàng",
        "desc": "Nghỉ ngơi, tham quan chùa Ba Vàng."
      },
      {
        "day": "09:00",
        "title": "Trekking núi Thành Đẳng",
        "desc": "Leo núi Thành Đẳng, check-in mốc đỉnh. 11:00 xuống núi về điểm tập kết, vệ sinh cá nhân."
      },
      {
        "day": "12:30",
        "title": "Ăn trưa tại nhà hàng",
        "desc": "Ăn trưa, nghỉ ngơi. 13:30 di chuyển sang đỉnh Phượng Hoàng."
      },
      {
        "day": "14:00",
        "title": "Trekking đỉnh Phượng Hoàng",
        "desc": "Trekking đến 17:00, check-in đồi cỏ cháy và ngắm hoàng hôn."
      },
      {
        "day": "18:30",
        "title": "Về Hà Nội",
        "desc": "Lên xe về Hà Nội."
      }
    ],
    "included": [
      "Xe ghế ngồi khứ hồi Hà Nội – Thành Đẳng – Phượng Hoàng",
      "Leader nhiều kinh nghiệm, 8 – 10 khách có 1 porter",
      "Nước suối 2 chai 500ml/khách",
      "Bữa trưa tại nhà hàng (suất 150.000đ)",
      "Huy chương leo núi bằng gỗ",
      "Gậy leo núi, đồ y tế cơ bản",
      "Bảo hiểm du lịch 20.000.000đ/vụ/người"
    ],
    "preparation": [
      "Trang phục màu nổi bật chụp ảnh",
      "Giày thể thao",
      "CCCD bản gốc"
    ]
  },
  {
    "id": 13,
    "code": "DG01",
    "slug": "da-giang-hoa-binh",
    "title": "Đà Giang Hòa Bình – Vịnh Ngòi Hoa & Hồ Mắt Ngọc",
    "category": "experience",
    "subCategory": "experience",
    "badge": "Hồ Mắt Ngọc",
    "altitudeBadge": "Lòng hồ Đà Giang",
    "image": "assets/images/tour-bai-dinh.jpg",
    "price": "790.000đ/người",
    "priceNum": 790000,
    "agencyPrice": "700.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Thứ 7 - Chủ Nhật hàng tuần",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "Trong ngày",
    "location": "Tân Lạc, Hòa Bình",
    "altitude": "Mặt hồ sông Đà",
    "trekDistance": "Khoảng 6 km trek + Chèo thuyền",
    "difficultyLevel": 1,
    "difficultyText": "Nhẹ nhàng - Trải nghiệm nước",
    "isFeatured": false,
    "reviews": 79,
    "shortSummary": "Du ngoạn vịnh Ngòi Hoa trên hồ Hòa Bình xanh biếc, khám phá Hồ Mắt Ngọc bí ẩn và hang động thạch nhũ kỳ vĩ.",
    "routeMap": "Từ Hà Nội đi cảng Ngòi Hoa (Hòa Bình). Đi thuyền qua vịnh Ngòi Hoa vào điểm leo, trekking ngắm hồ Mắt Ngọc; buổi chiều chọn đi động Hoa Tiên hoặc tắm hồ Mắt Ngọc.",
    "routeSteps": [
      "Hà Nội",
      "TP Hòa Bình",
      "Cảng Ngòi Hoa",
      "Thuyền vào điểm leo",
      "Hồ Mắt Ngọc",
      "Động Hoa Tiên"
    ],
    "historyStory": "Lòng hồ sông Đà được ví như 'Vịnh Hạ Long trên cạn của miền Tây Bắc'. Nơi đây nổi tiếng với phong cảnh sơn thủy hữu tình, dòng nước trong xanh như ngọc bích và bản sắc văn hóa Mường đặc sắc.",
    "description": "Một ngày trốn khói bụi thủ đô, hòa mình vào làn nước mát lành và thiên nhiên non xanh nước biếc của dòng sông Đà huyền thoại.",
    "departureDates": [
      "01/11/2026",
      "08/11/2026",
      "15/11/2026",
      "22/11/2026"
    ],
    "highlights": [
      "Đi thuyền trên vịnh Ngòi Hoa vào điểm leo giữa lòng hồ.",
      "Trekking check-in view hồ Mắt Ngọc nước xanh trong.",
      "Chiều tự chọn khám phá động Hoa Tiên hoặc tắm hồ Mắt Ngọc."
    ],
    "itinerary": [
      {
        "day": "05:00",
        "title": "Hà Nội – Cảng Ngòi Hoa",
        "desc": "Xe và hướng dẫn viên đón khách tại 55 Nguyễn Quốc Trị và 489 Hoàng Quốc Việt, đi cảng Ngòi Hoa. Dừng nghỉ, ăn sáng tại TP Hòa Bình."
      },
      {
        "day": "08:00",
        "title": "Đến điểm tập kết",
        "desc": "Nghỉ ngơi, khởi động cùng porter và hướng dẫn viên, chuẩn bị đồ trekking."
      },
      {
        "day": "08:30",
        "title": "Thuyền qua vịnh Ngòi Hoa",
        "desc": "Lên thuyền từ vịnh Ngòi Hoa vào điểm leo."
      },
      {
        "day": "09:00",
        "title": "Trekking Đà Giang",
        "desc": "Bắt đầu trekking, check-in view hồ Mắt Ngọc. 12:00 – 14:00 ăn trưa theo đoàn, nghỉ ngơi."
      },
      {
        "day": "14:00",
        "title": "Động Hoa Tiên hoặc tắm hồ",
        "desc": "Tự chọn đi động Hoa Tiên hoặc tắm hồ Mắt Ngọc."
      },
      {
        "day": "16:30",
        "title": "Về Hà Nội",
        "desc": "Lên xe, khoảng 20:00 về tới điểm đón ban đầu."
      }
    ],
    "included": [
      "Xe ghế ngồi khứ hồi Hà Nội – Vịnh Ngòi Hoa",
      "Vé thuyền khứ hồi 2 chiều",
      "Leader nhiều kinh nghiệm, 8 – 10 khách có 1 porter",
      "Nước suối 1 chai 500ml/khách",
      "Bữa trưa địa phương 150.000đ/người (xôi, thịt nướng, gà, hoa quả)",
      "Huy chương leo núi",
      "Gậy leo núi, đồ y tế cơ bản",
      "Bảo hiểm du lịch 20.000.000đ/vụ/người"
    ],
    "excluded": [
      "Chi phí chèo thuyền kayak"
    ],
    "preparation": [
      "Quần áo dự phòng thay khi tắm hồ",
      "Kem chống nắng",
      "CCCD bản gốc"
    ]
  },
  {
    "id": 14,
    "code": "CT01",
    "slug": "suoi-cua-tu",
    "title": "Trekking Suối Cửa Tử – Thái Nguyên (Khứ Hồi Hà Nội)",
    "category": "experience",
    "subCategory": "near_hanoi",
    "badge": "Vượt thác suối",
    "altitudeBadge": "Khu bảo tồn Đại Từ",
    "image": "assets/images/tour-nhiu-co-san.jpg",
    "price": "850.000đ/người",
    "priceNum": 850000,
    "agencyPrice": "800.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Thứ 7 - Chủ Nhật hàng tuần",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "Trong ngày",
    "location": "Đại Từ, Thái Nguyên",
    "altitude": "Chân núi Tam Đảo",
    "trekDistance": "Khoảng 8 – 10 km lội suối",
    "difficultyLevel": 2,
    "difficultyText": "Trung bình - Lội nước thú vị",
    "isFeatured": false,
    "reviews": 103,
    "shortSummary": "Trek xuyên rừng nguyên sinh Đại Từ theo suối đá, nghỉ chân ăn trưa bên thác lớn rồi quay lại đường cũ.",
    "routeMap": "Từ Hà Nội đi Thái Nguyên tới Cửa Tử (Khu bảo tồn thiên nhiên Đại Từ). Trek xuyên rừng theo những đoạn suối đá cuội đến thác lớn, ăn trưa rồi quay lại theo đường cũ; tổng khoảng 8 – 10 km cả hai chiều, 6 – 8 tiếng.",
    "routeSteps": [
      "Hà Nội",
      "Đại Từ (Thái Nguyên)",
      "Chân suối Cửa Tử",
      "Rừng và suối đá",
      "Thác lớn"
    ],
    "historyStory": "Suối Cửa Tử bắt nguồn từ sườn Đông dãy Tam Đảo chảy xuống thung lũng Hoàng Nông. Dòng nước mát lạnh quanh năm chảy len lỏi qua những khối đá cuội khổng lồ và rừng cây cổ thụ nhiệt đới xanh rì.",
    "description": "Trải nghiệm vượt suối tắm thác cực sảng khoái và xua tan mọi căng thẳng oi bức của mùa hè miền Bắc.",
    "departureDates": [
      "01/11/2026",
      "08/11/2026",
      "15/11/2026",
      "22/11/2026"
    ],
    "highlights": [
      "Trek xuyên rừng nguyên sinh Khu bảo tồn Đại Từ, men theo những đoạn suối đá mát lạnh.",
      "Nghỉ chân ở thác lớn: ngâm chân, chơi nước và ăn trưa ngay bên thác.",
      "Đủ đồ lội nước: áo phao, găng tay, dép lê; 8 khách có 1 porter."
    ],
    "itinerary": [
      {
        "day": "05:00",
        "title": "Hà Nội – Cửa Tử",
        "desc": "Xuất phát từ Hà Nội đi Thái Nguyên – Cửa Tử, ăn sáng dọc đường."
      },
      {
        "day": "08:00",
        "title": "Bắt đầu trek",
        "desc": "Chuẩn bị đồ, khởi động. 08:00 – 10:30 trek xuyên rừng Cửa Tử: đường suối nhiều đá cuội trơn, nhiều đoạn suối nhỏ, không khí mát."
      },
      {
        "day": "10:30",
        "title": "Thác lớn – ăn trưa",
        "desc": "Nghỉ ngơi, chụp ảnh, ngâm chân, chơi nước. Ăn trưa tại thác, nghỉ ngơi."
      },
      {
        "day": "13:30",
        "title": "Quay lại đường cũ",
        "desc": "Xuống theo đường cũ, giữ đội hình, không tách đoàn. Về chân suối khoảng 16:30."
      },
      {
        "day": "17:00",
        "title": "Về Hà Nội",
        "desc": "Lên xe, về Hà Nội khoảng 20:00."
      }
    ],
    "included": [
      "Xe du lịch khứ hồi Hà Nội – Cửa Tử",
      "Leader / hướng dẫn viên trekking nhiều kinh nghiệm, 8 khách có 1 porter",
      "Bữa trưa (gà, giò hoặc xúc xích, trứng luộc, xôi, rau sống, hoa quả)",
      "Nước suối 2 chai 500ml/khách",
      "Áo phao, găng tay, dép lê lội nước",
      "Huy chương trekking",
      "Đồ y tế cơ bản",
      "Bảo hiểm du lịch 20.000.000đ/vụ/người"
    ],
    "preparation": [
      "Giày lội suối hoặc quai hậu bám đá",
      "2 bộ quần áo khô thay",
      "Túi chống nước điện thoại",
      "CCCD bản gốc"
    ],
    "excluded": [
      "Đồ ăn chính ngoài chương trình, đồ uống cá nhân",
      "Hoá đơn thuế GTGT (không lấy hoá đơn thì không phải trả)"
    ]
  },
  {
    "id": 15,
    "code": "CP01",
    "slug": "cuc-phuong",
    "title": "Vườn Quốc Gia Cúc Phương – Mùa Bướm Rực Rỡ",
    "category": "experience",
    "subCategory": "near_hanoi",
    "badge": "Mùa bướm rừng già",
    "altitudeBadge": "Rừng quốc gia Cúc Phương",
    "image": "assets/images/tour-cuc-phuong.jpg",
    "price": "550.000đ/người",
    "priceNum": 550000,
    "agencyPrice": "500.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Thứ 7 - Chủ Nhật hàng tuần",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "Trong ngày",
    "location": "Nho Quan, Ninh Bình",
    "altitude": "Rừng nhiệt đới",
    "trekDistance": "Khoảng 7 km",
    "difficultyLevel": 1,
    "difficultyText": "Rất nhẹ nhàng",
    "isFeatured": false,
    "reviews": 89,
    "shortSummary": "Lạc bước giữa hàng vạn cánh bướm rợp trời, chiêm bái Cây Chò ngàn năm tuổi giữa rừng già Cúc Phương.",
    "routeMap": "Từ Hà Nội đi Ninh Bình (khoảng 120 km), mua vé vào rừng rồi đi xe khoảng 20 km đường rừng vào trung tâm vườn. Trekking đường bướm bay và rừng nguyên sinh tới cây Chò ngàn năm, chiều thăm Trung tâm cứu hộ linh trưởng và Hang Người Xưa nếu còn thời gian.",
    "routeSteps": [
      "Hà Nội",
      "Trung tâm VQG Cúc Phương",
      "Đường bướm bay",
      "Cây Chò ngàn năm",
      "Trung tâm cứu hộ linh trưởng"
    ],
    "historyStory": "Cúc Phương là vườn quốc gia đầu tiên tại Việt Nam, thành lập năm 1962. Nơi đây bảo tồn hệ động thực vật nhiệt đới vô cùng phong phú và nổi tiếng thế giới với mùa bướm hàng triệu con bay rợp trời vào mỗi độ đầu hạ.",
    "description": "Chuyến dã ngoại rừng già trong lành, khám phá thiên nhiên hoang dã kỳ thú phù hợp cả gia đình và trẻ nhỏ.",
    "departureDates": [
      "01/11/2026",
      "08/11/2026",
      "15/11/2026",
      "22/11/2026"
    ],
    "highlights": [
      "Mùa bướm đẹp nhất cuối tháng 4 – hết tháng 5; bướm bay nhiều nhất khoảng 9h – 11h sáng.",
      "Trekking rừng nguyên sinh tới cây Chò ngàn năm, biểu tượng của rừng Cúc Phương.",
      "Thăm Trung tâm cứu hộ linh trưởng và Hang Người Xưa (nếu còn thời gian)."
    ],
    "itinerary": [
      {
        "day": "05:30",
        "title": "Hà Nội – Cúc Phương",
        "desc": "Xuất phát từ Hà Nội đi Ninh Bình (khoảng 120 km), ăn sáng dọc đường."
      },
      {
        "day": "08:30",
        "title": "Vào Vườn quốc gia",
        "desc": "Mua vé vào rừng, đi xe khoảng 20 km đường rừng vào trung tâm vườn."
      },
      {
        "day": "09:00",
        "title": "Trekking mùa bướm",
        "desc": "Đi bộ cung đường rừng, check-in đường bướm bay trắng trời và rừng nguyên sinh. Đây là khung giờ bướm bay nhiều nhất."
      },
      {
        "day": "11:30",
        "title": "Cây Chò ngàn năm",
        "desc": "Tham quan cây Chò ngàn năm, nghỉ trưa, ăn nhẹ. 13:00 – 14:00 ăn trưa ở nhà hàng trong rừng hoặc picnic."
      },
      {
        "day": "14:00",
        "title": "Trek nhẹ, tham quan thêm",
        "desc": "Trung tâm cứu hộ linh trưởng, Hang Người Xưa (nếu còn thời gian)."
      },
      {
        "day": "15:30",
        "title": "Về Hà Nội",
        "desc": "Dừng ăn tối dọc đường, về tới Hà Nội khoảng 18:30 – 19:00."
      }
    ],
    "included": [
      "Xe du lịch khứ hồi Hà Nội – Cúc Phương",
      "Leader / hướng dẫn viên trekking nhiều kinh nghiệm",
      "Bữa trưa",
      "Nước suối 1 chai 500ml/khách/ngày",
      "Huy chương trekking, gậy leo núi, găng tay",
      "Đồ y tế cơ bản",
      "Bảo hiểm du lịch 20.000.000đ/vụ/người"
    ],
    "preparation": [
      "Trang phục thoải mái, chống muỗi",
      "Giày thể thao",
      "CCCD bản gốc"
    ],
    "excluded": [
      "Vé vào Vườn quốc gia Cúc Phương",
      "Đồ ăn chính ngoài chương trình, đồ uống cá nhân",
      "Hoá đơn thuế GTGT (không lấy hoá đơn thì không phải trả)"
    ]
  },
  {
    "id": 16,
    "code": "BV01",
    "slug": "ba-vi",
    "title": "Trekking Vườn Quốc Gia Ba Vì – Rừng & Suối",
    "category": "near_hanoi",
    "subCategory": "near_hanoi",
    "badge": "Trốn phố về rừng",
    "altitudeBadge": "🌲 VQG Ba Vì",
    "image": "assets/images/tour-ba-vi.jpg",
    "price": "750.000đ/người",
    "priceNum": 750000,
    "agencyPrice": "700.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Thứ 7 - Chủ Nhật hàng tuần",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "Trong ngày",
    "location": "Ba Vì, Hà Nội",
    "altitude": "VQG Ba Vì",
    "trekDistance": "Khoảng 8 km",
    "difficultyLevel": 2,
    "difficultyText": "Nhẹ nhàng",
    "isFeatured": false,
    "reviews": 112,
    "shortSummary": "Trekking đường mòn rừng Vườn quốc gia Ba Vì, ăn trưa bên suối dưới tán cây, cung đường mát mẻ gần Hà Nội.",
    "routeMap": "Từ Hà Nội đi Ba Vì. Nhận đồ, khởi động tại điểm trekking rồi đi theo đường mòn rừng trong Vườn quốc gia, ăn trưa bên suối, chiều xuống núi về điểm tập kết.",
    "routeSteps": [
      "Hà Nội",
      "Điểm trekking VQG Ba Vì",
      "Đường mòn rừng",
      "Suối – ăn trưa",
      "Điểm tập kết"
    ],
    "historyStory": "Dãy núi Ba Vì gắn liền với truyền thuyết Sơn Tinh – Thủy Tinh bất hủ trong tâm thức người Việt. Nơi đây có khí hậu á nhiệt đới mát mẻ quanh năm cùng những công trình kiến trúc Pháp cổ kính phủ đầy rêu phong.",
    "description": "Cung trekking gần gũi nhất với Hà Nội, không khí trong lành như Đà Lạt, thích hợp nạp lại năng lượng sau tuần làm việc bận rộn.",
    "departureDates": [
      "01/11/2026",
      "08/11/2026",
      "15/11/2026",
      "22/11/2026"
    ],
    "highlights": [
      "Trekking đường mòn rừng Vườn quốc gia Ba Vì với thảm thực vật phong phú.",
      "Ăn trưa bên suối dưới tán cây xanh mát, nghỉ ngơi trên núi.",
      "Cung trekking mát mẻ, gần Hà Nội, đi về trong ngày."
    ],
    "itinerary": [
      {
        "day": "05:30",
        "title": "Hà Nội – Ba Vì",
        "desc": "Xe và hướng dẫn viên đón khách tại 55 Nguyễn Quốc Trị và 489 Hoàng Quốc Việt, đi Ba Vì, ăn sáng trên đường."
      },
      {
        "day": "07:30",
        "title": "Đến điểm trekking",
        "desc": "Nhận đồ trekking, khởi động, nghe phổ biến hành trình."
      },
      {
        "day": "08:30",
        "title": "Trekking Ba Vì",
        "desc": "Đi theo đường mòn rừng, tham quan và check-in."
      },
      {
        "day": "11:30",
        "title": "Ăn trưa bên suối",
        "desc": "Ăn trưa nhẹ bên suối dưới tán cây, nghỉ ngơi trên núi."
      },
      {
        "day": "14:00",
        "title": "Xuống núi",
        "desc": "Xuống núi theo lộ trình an toàn. 16:00 – 16:30 về điểm tập kết, nghỉ ngơi, ăn hoa quả."
      },
      {
        "day": "17:00",
        "title": "Về Hà Nội",
        "desc": "Lên xe, 19:30 – 20:00 về tới điểm đón ban đầu."
      }
    ],
    "included": [
      "Xe ghế ngồi khứ hồi Hà Nội – Ba Vì",
      "Leader nhiều kinh nghiệm, 8 – 10 khách có 1 porter",
      "Nước suối 1 chai 500ml/khách",
      "Bữa trưa nhẹ trên núi",
      "Huy chương leo núi bằng gỗ",
      "Gậy leo núi, đồ y tế cơ bản",
      "Bảo hiểm du lịch 20.000.000đ/vụ/người"
    ],
    "preparation": [
      "Giày thể thao",
      "Áo khoác nhẹ",
      "CCCD bản gốc"
    ],
    "excluded": [
      "Vé vào Vườn quốc gia Ba Vì"
    ]
  },
  {
    "id": 17,
    "code": "HL01",
    "slug": "ham-lon",
    "title": "Chinh phục Đỉnh Hàm Lợn – Nóc nhà Thủ Đô (462m)",
    "category": "near_hanoi",
    "subCategory": "near_hanoi",
    "badge": "Nóc nhà Thủ Đô",
    "altitudeBadge": "Đỉnh 462m",
    "image": "assets/images/tour-ham-lon.jpg",
    "price": "300.000đ/người",
    "priceNum": 300000,
    "agencyPrice": "250.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Thứ 7 - Chủ Nhật hàng tuần",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "Trong ngày",
    "location": "Sóc Sơn, Hà Nội",
    "altitude": "462m",
    "trekDistance": "Khoảng 6 km",
    "difficultyLevel": 1,
    "difficultyText": "Nhẹ nhàng - Tập dượt thể lực",
    "isFeatured": false,
    "reviews": 98,
    "shortSummary": "Cung trekking dễ khoảng 6 km theo đường đất, dốc và rừng thông lên đỉnh Hàm Lợn – nóc nhà Thủ đô.",
    "routeMap": "Từ Hà Nội đi Sóc Sơn. Trekking theo đường mòn rừng, dốc đất và rừng thông lên đỉnh Hàm Lợn, ngắm toàn cảnh Sóc Sơn rồi xuống núi theo lộ trình an toàn.",
    "routeSteps": [
      "Hà Nội",
      "Sóc Sơn",
      "Chân núi Hàm Lợn",
      "Rừng thông – dốc đất",
      "Đỉnh Hàm Lợn (462m)"
    ],
    "historyStory": "Núi Hàm Lợn thuộc dãy Độc Tôn (Sóc Sơn), là đỉnh núi cao nhất Hà Nội (462m). Nơi đây từ lâu là 'thao trường' quen thuộc của cộng đồng phượt thủ miền Bắc tập dượt thể lực trước khi chinh phục các cung lớn như Fansipan hay Kỳ Quan San.",
    "description": "Chuyến dã ngoại cuối tuần vui vẻ, tiết kiệm, phù hợp nhóm bạn trẻ, sinh viên và các gia đình muốn vận động nhẹ nhàng.",
    "departureDates": [
      "26/10/2026",
      "02/11/2026",
      "09/11/2026",
      "16/11/2026"
    ],
    "highlights": [
      "Chạm đỉnh Hàm Lợn – 'nóc nhà Thủ đô', ngắm toàn cảnh Sóc Sơn.",
      "Cung đường đất khoảng 6 km với nhiều con dốc, xuyên rừng thông.",
      "Cung dễ, hợp người mới, nhóm bạn, sinh viên; về Hà Nội lúc 16:00."
    ],
    "itinerary": [
      {
        "day": "05:30",
        "title": "Hà Nội – Hàm Lợn",
        "desc": "Xe và hướng dẫn viên đón khách tại 55 Nguyễn Quốc Trị và 489 Hoàng Quốc Việt, đi núi Hàm Lợn. Ăn sáng tại Trang Thiều Camping."
      },
      {
        "day": "07:30",
        "title": "Chân núi Hàm Lợn",
        "desc": "Khởi động, phổ biến quy định trekking và an toàn đoàn."
      },
      {
        "day": "08:00",
        "title": "Trekking lên đỉnh",
        "desc": "Đi theo đường mòn rừng, dốc đất, rừng thông; nghỉ, uống nước, chụp ảnh dọc đường."
      },
      {
        "day": "10:30",
        "title": "Đỉnh Hàm Lợn",
        "desc": "Lên tới đỉnh, check-in, ngắm toàn cảnh Sóc Sơn. 11:30 – 12:30 ăn trưa nhẹ (tự chuẩn bị), nghỉ ngơi rồi xuống núi."
      },
      {
        "day": "14:00",
        "title": "Về Hà Nội",
        "desc": "Về điểm tập kết, vệ sinh cá nhân. 14:30 lên xe, 16:00 về tới điểm đón ban đầu."
      }
    ],
    "included": [
      "Xe ghế ngồi khứ hồi Hà Nội – Hàm Lợn",
      "Leader nhiều kinh nghiệm, 8 – 10 khách có 1 porter",
      "Bữa sáng tại chân núi",
      "Nước suối 1 chai 500ml/khách",
      "Huy chương leo núi bằng gỗ",
      "Gậy leo núi, đồ y tế cơ bản",
      "Bảo hiểm du lịch 20.000.000đ/vụ/người"
    ],
    "preparation": [
      "Giày thể thao bám tốt",
      "Mũ nón chống nắng",
      "Đồ ăn trưa nhẹ mang theo",
      "CCCD bản gốc"
    ],
    "excluded": [
      "Bữa trưa (tự chuẩn bị mang theo)"
    ]
  },
  {
    "id": 18,
    "code": "CT02",
    "slug": "suoi-cua-tu-thai-nguyen",
    "title": "Trải Nghiệm Suối Cửa Tử (Đón Tại Cửa Tử Thái Nguyên)",
    "category": "near_hanoi",
    "subCategory": "experience",
    "badge": "Lội suối vượt thác",
    "altitudeBadge": "Chân suối Cửa Tử",
    "image": "assets/images/tour-nhiu-co-san.jpg",
    "price": "399.000đ/người",
    "priceNum": 399000,
    "agencyPrice": "350.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Thứ 7 - Chủ Nhật hàng tuần",
    "pickupPoint": "Chân suối Cửa Tử, Đại Từ, Thái Nguyên",
    "duration": "Trong ngày",
    "location": "Đại Từ, Thái Nguyên",
    "altitude": "Chân thác Cửa Tử",
    "trekDistance": "Khoảng 8 – 10 km lội suối",
    "difficultyLevel": 2,
    "difficultyText": "Trung bình",
    "isFeatured": false,
    "reviews": 45,
    "shortSummary": "Dành cho khách tự đến Thái Nguyên: gặp leader tại chân suối Cửa Tử, trek rừng – suối tới thác lớn rồi quay lại đường cũ.",
    "routeMap": "Đón khách tại chân suối Cửa Tử (Khu bảo tồn thiên nhiên Đại Từ, Thái Nguyên). Trek xuyên rừng theo những đoạn suối đá cuội đến thác lớn, ăn trưa rồi quay lại theo đường cũ; tổng khoảng 8 – 10 km cả hai chiều.",
    "routeSteps": [
      "Chân suối Cửa Tử",
      "Rừng và suối đá",
      "Thác lớn",
      "Quay lại đường cũ"
    ],
    "historyStory": "Dành cho các nhóm bạn, gia đình tự lái xe ô tô hoặc xe máy lên Thái Nguyên, cần dịch vụ hướng dẫn an toàn, porter bản địa và trang thiết bị áo phao chuyên nghiệp.",
    "description": "Trải nghiệm lội suối vượt thác cực chill và an toàn với chi phí tiết kiệm nhất.",
    "departureDates": [
      "01/11/2026",
      "08/11/2026",
      "15/11/2026",
      "22/11/2026"
    ],
    "highlights": [
      "Trek xuyên rừng nguyên sinh Khu bảo tồn Đại Từ, men theo những đoạn suối đá mát lạnh.",
      "Nghỉ chân ở thác lớn: ngâm chân, chơi nước và ăn trưa ngay bên thác.",
      "Đủ đồ lội nước: áo phao, găng tay, dép lê; 8 khách có 1 porter."
    ],
    "itinerary": [
      {
        "day": "07:30",
        "title": "Đón tại chân suối",
        "desc": "Hướng dẫn viên và porter đón đoàn tại chân suối Cửa Tử (07:30 – 08:00)."
      },
      {
        "day": "08:00",
        "title": "Bắt đầu trek",
        "desc": "Chuẩn bị đồ, khởi động. 08:00 – 10:30 trek xuyên rừng Cửa Tử: đường suối nhiều đá cuội trơn, nhiều đoạn suối nhỏ, không khí mát."
      },
      {
        "day": "10:30",
        "title": "Thác lớn – ăn trưa",
        "desc": "Nghỉ ngơi, chụp ảnh, ngâm chân, chơi nước. Ăn trưa tại thác, nghỉ ngơi."
      },
      {
        "day": "13:30",
        "title": "Quay lại đường cũ",
        "desc": "Xuống theo đường cũ, giữ đội hình, không tách đoàn. Về chân suối khoảng 16:30."
      }
    ],
    "included": [
      "Leader / hướng dẫn viên trekking nhiều kinh nghiệm, 8 khách có 1 porter",
      "Bữa trưa (gà, giò hoặc xúc xích, trứng luộc, xôi, rau sống, hoa quả)",
      "Nước suối 2 chai 500ml/khách",
      "Áo phao, găng tay, dép lê lội nước",
      "Huy chương trekking",
      "Đồ y tế cơ bản",
      "Bảo hiểm du lịch 20.000.000đ/vụ/người"
    ],
    "preparation": [
      "Giày lội suối bám đá",
      "Quần áo khô thay",
      "CCCD bản gốc"
    ],
    "excluded": [
      "Đồ ăn chính ngoài chương trình, đồ uống cá nhân",
      "Hoá đơn thuế GTGT (không lấy hoá đơn thì không phải trả)"
    ]
  },
  {
    "id": 19,
    "code": "CHARITY-01",
    "slug": "ao-am-cho-em",
    "title": "Áo Ấm Cho Em – Thiện Nguyện Mù Cang Chải",
    "category": "charity",
    "subCategory": "charity",
    "badge": "Lan tỏa yêu thương",
    "altitudeBadge": "Vùng cao Tây Bắc",
    "image": "assets/images/tour-thien-nguyen.jpg",
    "price": "1.250.000đ/người",
    "priceNum": 1250000,
    "agencyPrice": "1.100.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Tháng 11 & 12",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "2 ngày 1 đêm",
    "location": "Mù Cang Chải, Yên Bái",
    "altitude": "1.500m",
    "trekDistance": "Khoảng 6 km",
    "difficultyLevel": 1,
    "difficultyText": "Nhẹ nhàng",
    "isFeatured": false,
    "reviews": 56,
    "shortSummary": "Hành trình mang áo ấm và quà tặng đến với các em nhỏ điểm trường vùng cao khó khăn tại Mù Cang Chải.",
    "routeMap": "Từ Hà Nội qua đèo Khau Phạ đến các điểm trường mầm non và tiểu học vùng sâu tại Mù Cang Chải (Yên Bái). Trao quà thiện nguyện, giao lưu văn nghệ và trekking nhẹ thăm bản làng người Mông.",
    "routeSteps": [
      "Hà Nội",
      "Đèo Khau Phạ",
      "Điểm trường vùng cao",
      "Treo áo ấm & Tặng quà",
      "Giao lưu bản Mông"
    ],
    "historyStory": "Chương trình thường niên của cộng đồng Đi Cùng Gió nhằm kết nối những trái tim nhân ái, trao gửi sự ấm áp đến trẻ em vùng cao trước mùa đông giá buốt.",
    "description": "Một chuyến đi đong đầy ý nghĩa nhân văn, nơi mỗi bước chân đều mang lại nụ cười và niềm hy vọng cho các em nhỏ vùng cao.",
    "departureDates": [
      "15/11/2026",
      "29/11/2026",
      "13/12/2026"
    ],
    "highlights": [
      "Trực tiếp trao tận tay những chiếc áo ấm, sách vở và bữa ăn dinh dưỡng cho các em nhỏ khó khăn.",
      "Giao lưu nhảy sạp, đốt lửa trại ấm áp cùng đồng bào vùng cao.",
      "Ngắm hoàng hôn đèo Khau Phạ – một trong 'Tứ đại đỉnh đèo' Tây Bắc."
    ],
    "itinerary": [
      {
        "day": "Ngày 1",
        "title": "Hà Nội – Khau Phạ – Điểm trường Mù Cang Chải",
        "desc": "Xe đón tại Hà Nội. Chiều đến điểm trường trao quà áo ấm, đồ dùng học tập cho các bé."
      },
      {
        "day": "Ngày 2",
        "title": "Giao lưu bản làng – Hà Nội",
        "desc": "Trekking thăm bản người Mông, thưởng thức đặc sản xôi nếp Tú Lệ. Chiều về lại Hà Nội."
      }
    ],
    "included": [
      "Xe du lịch khứ hồi",
      "Homestay bản địa",
      "Các bữa ăn vùng cao",
      "Điều phối viên thiện nguyện",
      "Bảo hiểm du lịch"
    ],
    "preparation": [
      "Quần áo ấm",
      "Tấm lòng nhiệt huyết",
      "CCCD bản gốc"
    ]
  },
  {
    "id": 20,
    "code": "CHARITY-02",
    "slug": "tu-sach-vung-cao",
    "title": "Tủ Sách Vùng Cao – Tiếp Bước Nậm Có Yên Bái",
    "category": "charity",
    "subCategory": "charity",
    "badge": "Gieo mầm tri thức",
    "altitudeBadge": "Xã Nậm Có",
    "image": "assets/images/tour-mu-cang-chai.jpg",
    "price": "1.200.000đ/người",
    "priceNum": 1200000,
    "agencyPrice": "1.050.000đ",
    "minPax": "Từ 5 khách",
    "departureFrequency": "Tháng 11 & 12",
    "pickupPoint": "55 Nguyễn Quốc Trị & 489 Hoàng Quốc Việt, Hà Nội",
    "duration": "2 ngày 1 đêm",
    "location": "Mù Cang Chải, Yên Bái",
    "altitude": "1.400m",
    "trekDistance": "Khoảng 6 km",
    "difficultyLevel": 1,
    "difficultyText": "Nhẹ nhàng",
    "isFeatured": false,
    "reviews": 42,
    "shortSummary": "Xây dựng tủ sách tri thức, trao học bổng khuyến học và hỗ trợ sửa chữa phòng học cho trẻ em vùng cao Nậm Có.",
    "routeMap": "Từ Hà Nội di chuyển vào xã đặc biệt khó khăn Nậm Có (huyện Mù Cang Chải, Yên Bái). Lắp đặt tủ sách, sơn sửa lớp học và tổ chức ngày hội đọc sách cùng các em nhỏ.",
    "routeSteps": [
      "Hà Nội",
      "Nghĩa Lộ",
      "Xã Nậm Có",
      "Điểm trường",
      "Ngày hội đọc sách"
    ],
    "historyStory": "Dự án phi lợi nhuận hướng tới mục tiêu mang sách truyện hay và nguồn cảm hứng học tập đến với trẻ em các thôn bản xa xôi hẻo lánh vùng Tây Bắc.",
    "description": "Cùng Đi Cùng Gió gieo mầm tri thức, mang lại tương lai tươi sáng hơn cho thế hệ măng non vùng cao.",
    "departureDates": [
      "22/11/2026",
      "06/12/2026",
      "20/12/2026"
    ],
    "highlights": [
      "Trực tiếp lắp đặt tủ sách với hơn 500 đầu sách truyện ý nghĩa cho trường học.",
      "Tổ chức các trò chơi tập thể, kể chuyện và đố vui có thưởng cùng các em.",
      "Thưởng thức không gian thanh bình và tình cảm nồng ấm của người dân bản địa."
    ],
    "itinerary": [
      {
        "day": "Ngày 1",
        "title": "Hà Nội – Xã Nậm Có",
        "desc": "Khởi hành sớm từ Hà Nội. Chiều lắp đặt tủ sách, sơn sửa bàn ghế lớp học."
      },
      {
        "day": "Ngày 2",
        "title": "Ngày hội sách & Về Hà Nội",
        "desc": "Tổ chức ngày hội đọc sách cùng các em học sinh. Chiều lên xe về lại thủ đô lúc 20:00."
      }
    ],
    "included": [
      "Xe đưa đón khứ hồi",
      "Homestay bản địa",
      "Bữa ăn địa phương",
      "Chi phí điều phối dự án",
      "Bảo hiểm du lịch"
    ],
    "preparation": [
      "Sách truyện mang theo ủng hộ",
      "Giày thể thao",
      "CCCD bản gốc"
    ]
  }
];

// ==========================================
// 2. DEPARTURE SCHEDULE: tours shown in the sidebar; dates come from upcomingDepartures() (departures.js)
// ==========================================
const SCHEDULE_TOUR_IDS = [2, 1, 3, 5, 4];

// ==========================================
// 3. REVIEWS & TESTIMONIALS DATA
// ==========================================
const TESTIMONIALS_DATA = [
  {
    id: 1,
    name: 'Nguyễn Thu Hà',
    role: 'Trekking Tà Xùa – Săn mây',
    verified: true,
    avatar: 'assets/images/avatar-ha.jpg',
    comment: 'Cung đường sống lưng khủng long Tà Xùa đẹp nín thở, hướng dẫn viên nhiệt tình, đồ ăn ngon. Cảm ơn Trekking Đi Cùng Gió đã cho mình một hành trình thật đáng nhớ!',
    rating: 5,
    date: '18/10/2026'
  },
  {
    id: 2,
    name: 'Lê Minh Đức',
    role: 'Trekking Yên Tử – Chùa Đồng',
    verified: true,
    avatar: 'assets/images/avatar-duc.jpg',
    comment: 'Lần đầu leo bộ Yên Tử mà được chạm tay vào Chùa Đồng lúc bình minh mây ngàn. Anh em leader chăm sóc chu đáo, huy chương gỗ độc quyền kỷ niệm rất đẹp.',
    rating: 5,
    date: '12/10/2026'
  },
  {
    id: 3,
    name: 'Trần Thị Mai',
    role: 'Kỳ Quan San – Đỉnh núi hùng vĩ',
    verified: true,
    avatar: 'assets/images/avatar-mai.jpg',
    comment: 'Đỉnh Kỳ Quan San quả thực xứng danh ngọn núi kỳ vĩ. Bình minh Đồi Muối biển mây bạt ngàn vượt xa mọi sự tưởng tượng. Đi Cùng Gió tổ chức cực kỳ chuyên nghiệp!',
    rating: 5,
    date: '05/10/2026'
  }
];

// ==========================================
// 4. APP STATE
// ==========================================
let currentCategory = 'all';
let currentDifficulty = 'all';
let currentDuration = 'all';
let currentSort = 'popular';
let searchKeyword = '';
let showAllTours = false;

let heroCurrentIndex = 0;
let heroSlideTimer = null;

// Load Wishlist from LocalStorage
let wishlist = new Set();
try {
  const savedWishlist = localStorage.getItem('dicunggio_wishlist');
  if (savedWishlist) {
    wishlist = new Set(JSON.parse(savedWishlist));
  }
} catch (e) {
  console.warn('LocalStorage error:', e);
}

// ==========================================
// 5. INITIALIZATION ON DOM READY
// ==========================================
function initApp() {
  initHeroSlider();
  renderTours();
  renderSchedule();
  setupCategoryFilter();
  setupScrollSpy();
  setupScrollReveal();
  updateWishlistBadges();
  setupMobileNav();
  initLucideIcons();
}

function setupMobileNav() {
  const drawer = document.getElementById('mobile-nav-drawer');
  const backdrop = document.getElementById('mobile-nav-backdrop');
  const openBtn = document.getElementById('mobile-menu-btn');
  if (!drawer || !backdrop || !openBtn) return;
  const toggle = (open) => {
    drawer.classList.toggle('-translate-x-full', !open);
    backdrop.classList.toggle('hidden', !open);
    document.body.classList.toggle('overflow-hidden', open);
    openBtn.setAttribute('aria-expanded', String(open));
  };
  openBtn.setAttribute('aria-controls', 'mobile-nav-drawer');
  openBtn.addEventListener('click', () => toggle(true));
  document.getElementById('mobile-menu-close')?.addEventListener('click', () => toggle(false));
  backdrop.addEventListener('click', () => toggle(false));
  drawer.querySelectorAll('a[href^="#"]').forEach(a => a.addEventListener('click', () => toggle(false)));
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') toggle(false); });
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initApp);
} else {
  initApp();
}

function initLucideIcons() {
  if (typeof lucide !== 'undefined' && lucide.createIcons) {
    lucide.createIcons();
  }
}

// Utility: format number to Vietnamese currency VND
function formatCurrency(amount) {
  return new Intl.NumberFormat('vi-VN').format(amount) + 'đ';
}

// ==========================================
// 6. HERO MULTI-SLIDE CONTROLLER (KEN BURNS)
// ==========================================
function initHeroSlider() {
  const slides = document.querySelectorAll('.hero-slide');
  const dots = document.querySelectorAll('.hero-dot');
  if (!slides.length) return;

  function showSlide(index) {
    slides.forEach((slide, i) => {
      if (i === index) {
        slide.classList.add('active');
      } else {
        slide.classList.remove('active');
      }
    });

    dots.forEach((dot, i) => {
      if (i === index) {
        dot.classList.add('active');
        dot.classList.remove('opacity-60');
      } else {
        dot.classList.remove('active');
        dot.classList.add('opacity-60');
      }
    });

    heroCurrentIndex = index;
  }

  window.prevHeroSlide = function() {
    let newIndex = heroCurrentIndex - 1;
    if (newIndex < 0) newIndex = slides.length - 1;
    showSlide(newIndex);
    resetHeroTimer();
  };

  window.nextHeroSlide = function() {
    let newIndex = (heroCurrentIndex + 1) % slides.length;
    showSlide(newIndex);
    resetHeroTimer();
  };

  window.goToHeroSlide = function(index) {
    showSlide(index);
    resetHeroTimer();
  };

  function resetHeroTimer() {
    if (heroSlideTimer) clearInterval(heroSlideTimer);
    heroSlideTimer = setInterval(() => {
      window.nextHeroSlide();
    }, 6500);
  }

  resetHeroTimer();
}

// ==========================================
// 7. RENDER TOURS (SMART TREKKING FILTER & CARDS)
// ==========================================
function renderTours(category = currentCategory) {
  const container = document.getElementById('tour-grid-container');
  if (!container) return;

  currentCategory = category;
  let filtered = [...TOURS_DATA];

  // 1. Category filter
  if (currentCategory !== 'all') {
    filtered = filtered.filter(t => t.category === currentCategory || t.subCategory === currentCategory);
  }

  // 2. Difficulty filter
  if (currentDifficulty === 'easy') {
    filtered = filtered.filter(t => (t.difficultyLevel || 2) <= 2);
  } else if (currentDifficulty === 'medium') {
    filtered = filtered.filter(t => t.difficultyLevel === 3);
  } else if (currentDifficulty === 'hard') {
    filtered = filtered.filter(t => (t.difficultyLevel || 3) >= 4);
  }

  // 3. Duration filter
  if (currentDuration === 'day') {
    filtered = filtered.filter(t => (t.duration || '').toLowerCase().includes('trong ngày'));
  } else if (currentDuration === '2d1n') {
    filtered = filtered.filter(t => (t.duration || '').toLowerCase().includes('2 ngày'));
  } else if (currentDuration === '3d2n') {
    filtered = filtered.filter(t => (t.duration || '').toLowerCase().includes('3 ngày'));
  }

  // 4. Keyword search
  if (searchKeyword) {
    filtered = filtered.filter(t => {
      const haystack = foldText([t.title, t.location, t.shortSummary, t.code, t.altitude].join(' '));
      return haystack.includes(foldText(searchKeyword));
    });
  }

  // 5. Sorting
  if (currentSort === 'price-asc') {
    filtered.sort((a, b) => (a.priceNum || 0) - (b.priceNum || 0));
  } else if (currentSort === 'price-desc') {
    filtered.sort((a, b) => (b.priceNum || 0) - (a.priceNum || 0));
  } else if (currentSort === 'altitude-desc') {
    const parseAlt = (s) => parseInt((s || '').replace(/\D/g, '') || '0', 10);
    filtered.sort((a, b) => parseAlt(b.altitude) - parseAlt(a.altitude));
  } else {
    // popular: featured first, then reviews desc
    filtered.sort((a, b) => {
      if (a.isFeatured && !b.isFeatured) return -1;
      if (!a.isFeatured && b.isFeatured) return 1;
      return (b.reviews || 0) - (a.reviews || 0);
    });
  }

  // UI Count & Reset Button
  const countEl = document.getElementById('filter-result-count');
  const resetBtn = document.getElementById('filter-reset-btn');
  const hasActiveFilters = currentCategory !== 'all' || currentDifficulty !== 'all' || currentDuration !== 'all' || currentSort !== 'popular' || searchKeyword !== '';

  if (resetBtn) {
    if (hasActiveFilters || showAllTours) {
      resetBtn.classList.remove('hidden');
      resetBtn.classList.add('inline-flex');
    } else {
      resetBtn.classList.add('hidden');
      resetBtn.classList.remove('inline-flex');
    }
  }

  // Display limited or full
  let displayTours = filtered;
  if (!hasActiveFilters && !showAllTours) {
    displayTours = filtered.slice(0, 4);
    if (countEl) countEl.textContent = `Hiển thị 4 tour tiêu biểu (${filtered.length} tour có sẵn)`;
  } else {
    if (countEl) countEl.textContent = `Tìm thấy ${filtered.length} hành trình phù hợp`;
  }

  // Empty state if 0 tours found
  if (displayTours.length === 0) {
    container.innerHTML = `
      <div class="col-span-full py-12 px-6 text-center bg-white rounded-2xl border border-gray-100 space-y-4">
        <div class="w-16 h-16 mx-auto rounded-full bg-emerald-50 text-forest flex items-center justify-center">
          <i data-lucide="compass" class="w-8 h-8 text-forest"></i>
        </div>
        <h4 class="text-base font-bold text-gray-900">Không tìm thấy cung đường phù hợp</h4>
        <p class="text-xs text-gray-500 max-w-md mx-auto">
          Hãy thử nới lỏng bộ lọc hoặc tìm kiếm với từ khóa khác (ví dụ: Tà Xùa, Yên Tử, Fansipan, Kỳ Quan San...).
        </p>
        <button 
          type="button" 
          onclick="resetTourFilters()" 
          class="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-forest text-white text-xs font-bold hover:bg-forest/90 transition-all cursor-pointer"
        >
          <i data-lucide="rotate-ccw" class="w-3.5 h-3.5"></i>
          <span>Đặt lại toàn bộ lọc</span>
        </button>
      </div>
    `;
    initLucideIcons();
    return;
  }

  container.innerHTML = displayTours.map(tour => {
    const isLiked = wishlist.has(tour.id);
    const displayPrice = tour.priceNum ? formatCurrency(tour.priceNum) : tour.price.replace('/người', '');
    
    // Clean distance string
    let shortDist = (tour.trekDistance || '12km').replace(/Khoảng\s*/gi, '').split('(')[0].trim();
    if (shortDist.length > 13) shortDist = shortDist.substring(0, 11) + '...';

    return `
      <div class="tour-card bg-white rounded-2xl overflow-hidden border border-gray-100 shadow-sm hover:shadow-md transition-all duration-300 flex flex-col h-full justify-between group">
        
        <!-- Tour Image Container -->
        <div class="relative overflow-hidden aspect-[4/3] bg-gray-100 cursor-pointer shrink-0" onclick="openTourDetailModal(${tour.id})">
          <img 
            src="${tour.image}" 
            alt="${tour.title}" 
            loading="lazy" 
            onerror="this.onerror=null; this.src='assets/images/tour-yen-tu.jpg';"
            class="tour-card-image w-full h-full object-cover transition-transform duration-500 group-hover:scale-108"
          />
          
          <!-- Category & Altitude Badges (Top Left Corner) -->
          <div class="absolute top-2.5 left-2.5 z-10 flex items-center gap-1.5 max-w-[calc(100%-46px)] flex-wrap">
            <span class="backdrop-blur-md bg-[#1E4D3B]/90 text-white text-[10.5px] font-bold px-2 py-0.5 rounded-full shadow-sm truncate">
              ${tour.badge}
            </span>
            <span class="backdrop-blur-md bg-black/65 text-emerald-200 text-[10px] font-bold px-2 py-0.5 rounded-md shadow-sm shrink-0">
              ${tour.altitudeBadge || '⛰️ ' + tour.altitude}
            </span>
          </div>

          <!-- Wishlist Heart Button (Top Right Corner) -->
          <button 
            type="button" 
            onclick="toggleWishlist(${tour.id}, event)" 
            title="${isLiked ? 'Bỏ yêu thích' : 'Lưu tour yêu thích'}"
            class="heart-btn absolute top-2.5 right-2.5 z-20 w-7 h-7 rounded-full bg-white/85 backdrop-blur-md flex items-center justify-center text-gray-700 hover:text-red-500 hover:bg-white transition-all shadow-sm ${isLiked ? 'active' : ''}"
          >
            <i data-lucide="heart" class="w-3.5 h-3.5 transition-colors ${isLiked ? 'fill-red-500 text-red-500' : ''}"></i>
          </button>

          <!-- Fast Spec Bar: Difficulty & Distance (Bottom Left Corner) -->
          <div class="absolute bottom-2.5 left-2.5 z-10">
            <span class="backdrop-blur-md bg-black/65 text-white text-[10.5px] font-semibold px-2.5 py-1 rounded-md shadow-sm flex items-center gap-1.5">
              <span class="text-amber-300 font-bold">⚡ Độ khó: ${tour.difficultyLevel || 3}/5</span>
              <span class="text-white/40">•</span>
              <span class="text-emerald-300 font-bold">🥾 ${shortDist}</span>
            </span>
          </div>

          <!-- Real Photo indicator (Bottom Right Corner) -->
          ${tour.gallery && tour.gallery.length > 0 ? `
            <div class="absolute bottom-2.5 right-2.5 z-10">
              <span class="backdrop-blur-md bg-black/65 text-white text-[10px] font-medium px-2 py-0.5 rounded-md shadow-sm flex items-center gap-1">
                <i data-lucide="camera" class="w-3 h-3 text-emerald-300"></i>
                <span>${tour.gallery.length} ảnh</span>
              </span>
            </div>
          ` : ''}

          <!-- Hover Overlay -->
          <div class="absolute inset-0 backdrop-blur-[2px] bg-black/45 opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex flex-col items-center justify-center p-3 text-center pointer-events-none">
            <span class="px-3.5 py-1.5 rounded-full bg-white text-forest text-xs font-bold shadow-lg transform translate-y-2 group-hover:translate-y-0 transition-transform duration-300 flex items-center gap-1.5">
              <i data-lucide="compass" class="w-3.5 h-3.5 text-forest"></i>
              <span>Xem chi tiết tour</span>
            </span>
            <p class="text-[11px] text-white/95 font-medium mt-2 drop-shadow-sm px-2 leading-snug">
              📍 Lộ trình • Lịch sử • Chính sách hoàn hủy
            </p>
          </div>
        </div>

        <!-- Tour Body Content -->
        <div class="p-3.5 flex flex-col flex-1 justify-between">
          <div>
            <!-- Meta Details: Location & History Story Button -->
            <div class="flex items-center justify-between text-[11px] text-gray-500 mb-2 gap-2 h-5">
              <span class="flex items-center gap-1 min-w-0 flex-1 truncate">
                <i data-lucide="map-pin" class="w-3 h-3 text-forest shrink-0"></i>
                <span class="truncate font-medium text-gray-600">${tour.location}</span>
              </span>
              <button 
                type="button" 
                onclick="openTourDetailModal(${tour.id}, 2); event.stopPropagation();" 
                class="inline-flex items-center gap-1 text-[10.5px] font-bold text-forest hover:text-forest-dark bg-emerald-50/90 hover:bg-emerald-100 px-1.5 py-0.5 rounded transition-colors shrink-0 whitespace-nowrap cursor-pointer"
                title="Xem lịch sử & câu chuyện địa danh"
              >
                <i data-lucide="book-open" class="w-3 h-3 text-forest shrink-0"></i>
                <span>Câu chuyện</span>
              </button>
            </div>

            <!-- Title: Locked to h-[40px] for consistent 2-line alignment -->
            <h3 
              class="font-bold text-gray-900 text-[13.5px] leading-snug line-clamp-2 h-[40px] tracking-tight group-hover:text-forest transition-colors cursor-pointer" 
              title="${tour.title}"
            >
              <a href="tours/${tour.slug}.html">${tour.title}</a>
            </h3>

            <!-- 1-line / 2-line Short Summary Description: Locked to h-[36px] -->
            <p class="text-xs text-gray-600 line-clamp-2 mt-1 mb-2 leading-relaxed h-[36px]" title="${tour.shortSummary || tour.description}">
              ${tour.shortSummary || tour.description}
            </p>

            <!-- Commitment Tag & Schedule: Locked to h-6 -->
            <div class="flex items-center gap-1.5 mb-2.5 h-6">
              <span class="px-2 py-0.5 rounded-md bg-emerald-50 text-forest text-[10px] font-bold border border-emerald-100/80 flex items-center gap-1 shrink-0">
                <i data-lucide="check" class="w-3 h-3 text-forest"></i>
                <span>${tour.minPax}</span>
              </span>
              <span class="text-[10px] text-gray-500 font-medium truncate flex-1" title="${tour.departureFrequency}">
                ${tour.departureFrequency}
              </span>
            </div>

            <!-- Price & Duration: Clearly separated to prevent text collision -->
            <div class="flex items-center justify-between gap-2 pt-2 border-t border-gray-100/90">
              <div class="flex flex-col min-w-0">
                <span class="text-[9.5px] text-gray-400 font-semibold uppercase tracking-wider">Trọn gói từ</span>
                <div class="flex items-baseline gap-0.5">
                  <span class="text-[15px] xl:text-[16px] font-black text-[#1E4D3B] tracking-tight leading-none">
                    ${displayPrice}
                  </span>
                  <span class="text-[10px] text-gray-500 font-normal">/khách</span>
                </div>
              </div>
              <div class="shrink-0 text-right">
                <span class="inline-block text-[10.5px] text-gray-600 font-medium bg-gray-100/80 px-2 py-0.5 rounded-md border border-gray-200/50 whitespace-nowrap">
                  ${tour.duration}
                </span>
              </div>
            </div>
          </div>

          <!-- Bottom: Rating & Direct Book Button: Laser-aligned horizontally -->
          <div class="mt-3 pt-3 border-t border-gray-100 flex items-center justify-between gap-1">
            <div class="flex items-center gap-1 shrink-0">
              <div class="flex text-amber-400">
                <i data-lucide="star" class="w-3 h-3 fill-amber-400 text-amber-400"></i>
                <i data-lucide="star" class="w-3 h-3 fill-amber-400 text-amber-400"></i>
                <i data-lucide="star" class="w-3 h-3 fill-amber-400 text-amber-400"></i>
                <i data-lucide="star" class="w-3 h-3 fill-amber-400 text-amber-400"></i>
                <i data-lucide="star" class="w-3 h-3 fill-amber-400 text-amber-400"></i>
              </div>
              <span class="text-[10.5px] text-gray-400 font-semibold">(${tour.reviews || 120})</span>
            </div>

            <button 
              type="button" 
              onclick="openSmartBookingModal(${tour.id}); event.stopPropagation();"
              class="btn-shine whitespace-nowrap px-3 py-1.5 rounded-lg bg-[#1E4D3B] text-white text-[11px] font-bold shrink-0 hover:bg-forest/90 hover:scale-102 active:scale-95 transition-all shadow-sm cursor-pointer flex items-center gap-1"
            >
              <span>Đăng ký ngay</span>
              <i data-lucide="arrow-right" class="w-3 h-3"></i>
            </button>
          </div>

        </div>

      </div>
    `;
  }).join('');

  initLucideIcons();
}

// ==========================================
// 8. RENDER DEPARTURE SCHEDULE (RIGHT 28%)
// ==========================================
function renderSchedule() {
  const container = document.getElementById('schedule-list-container');
  if (!container) return;

  const items = SCHEDULE_TOUR_IDS
    .map(id => TOURS_DATA.find(t => t.id === id))
    .filter(Boolean)
    .map(tour => ({ tour, date: upcomingDepartures(tour, 1)[0] }))
    .filter(item => item.date)
    .sort((a, b) => parseVnDate(a.date) - parseVnDate(b.date));

  container.innerHTML = items.map(({ tour, date }) => {
    const [day, month] = date.split('/');
    return `
      <div 
        onclick="openTourDetailModal(${tour.id})"
        class="schedule-row p-2.5 rounded-xl bg-gray-50/70 border border-gray-100/80 flex items-center justify-between gap-2.5 cursor-pointer group hover:bg-emerald-50/60 hover:border-emerald-200/80 hover:shadow-xs transition-all relative"
        title="Bấm để giữ chỗ hoặc xem lịch trình chi tiết"
      >
        <!-- Date Block -->
        <div class="flex items-center gap-2.5 min-w-0 flex-1">
          <div class="w-10 h-10 rounded-xl bg-[#1E4D3B] text-white flex flex-col items-center justify-center shadow-xs group-hover:scale-105 transition-transform shrink-0">
            <span class="text-sm font-black leading-none">${day}</span>
            <span class="text-[9px] font-bold uppercase tracking-wider text-emerald-200 mt-0.5">Th${Number(month)}</span>
          </div>

          <div class="min-w-0 flex-1">
            <div class="flex items-center gap-1.5">
              <span class="text-[9px] font-extrabold px-1.5 py-0.2 rounded bg-emerald-100 text-forest shrink-0">${tour.code}</span>
              <h4 class="text-xs font-bold text-gray-900 group-hover:text-forest transition-colors truncate" title="${tour.title}">
                ${tour.title}
              </h4>
            </div>
            <span class="text-[10.5px] text-gray-500 font-medium truncate block mt-0.5">${tour.duration} • Hà Nội</span>
          </div>
        </div>

        <!-- Price & Status Badge -->
        <div class="text-right shrink-0 pl-1.5 min-w-[75px]">
          <span class="block text-xs font-black text-[#1E4D3B] whitespace-nowrap">${tour.price.replace('/người', '')}</span>
          <span class="badge-seat badge-open text-[9.5px] inline-block mt-0.5 whitespace-nowrap">Nhận khách</span>
        </div>
      </div>
    `;
  }).join('');

  initLucideIcons();
}

// ==========================================
// 9. CATEGORY BAR & SMART FILTER CONTROLLERS
// ==========================================
function setupCategoryFilter() {
  const items = document.querySelectorAll('.category-item');
  items.forEach(item => {
    item.addEventListener('click', (e) => {
      e.preventDefault();
      const cat = item.getAttribute('data-category');
      filterByCategory(cat);
    });
  });
}

function filterByCategory(cat) {
  currentCategory = cat;
  if (cat === 'all') {
    showAllTours = true;
  }

  // Update Category Bar active classes
  const items = document.querySelectorAll('.category-item');
  items.forEach(item => {
    const itemCat = item.getAttribute('data-category');
    if (itemCat === cat) {
      item.classList.add('active');
    } else {
      item.classList.remove('active');
    }
  });

  // Smooth fade-in re-render of tours
  const grid = document.getElementById('tour-grid-container');
  if (grid) {
    grid.style.opacity = '0';
    grid.style.transform = 'translateY(8px)';
    grid.style.transition = 'all 0.3s cubic-bezier(0.16, 1, 0.3, 1)';
    setTimeout(() => {
      renderTours(cat);
      grid.style.opacity = '1';
      grid.style.transform = 'translateY(0)';
    }, 180);
  }

  // Update Title text
  const titleEl = document.getElementById('section-tour-title');
  if (titleEl) {
    const titles = {
      all: 'Tất Cả Tour Chinh Phục',
      trekking: 'Tour Trekking Chinh Phục',
      spiritual: 'Tour Hành Hương Tâm Linh',
      experience: 'Tour Trải Nghiệm & Thiên Nhiên',
      charity: 'Tour Thiện Nguyện Ý Nghĩa',
      near_hanoi: 'Tour Gần Hà Nội Trong Ngày'
    };
    titleEl.textContent = titles[cat] || 'Danh Sách Tour';
  }
}
window.filterByCategory = filterByCategory;

function handleTourFilterChange() {
  const searchInput = document.getElementById('tour-search-input');
  const clearBtn = document.getElementById('tour-search-clear');
  const diffSelect = document.getElementById('filter-difficulty');
  const durSelect = document.getElementById('filter-duration');
  const sortSelect = document.getElementById('filter-sort');

  searchKeyword = searchInput ? searchInput.value.trim().toLowerCase() : '';
  currentDifficulty = diffSelect ? diffSelect.value : 'all';
  currentDuration = durSelect ? durSelect.value : 'all';
  currentSort = sortSelect ? sortSelect.value : 'popular';

  if (clearBtn) {
    if (searchKeyword) {
      clearBtn.classList.remove('hidden');
    } else {
      clearBtn.classList.add('hidden');
    }
  }

  renderTours();
}
window.handleTourFilterChange = handleTourFilterChange;

function clearTourSearch() {
  const searchInput = document.getElementById('tour-search-input');
  if (searchInput) {
    searchInput.value = '';
  }
  handleTourFilterChange();
}
window.clearTourSearch = clearTourSearch;

function resetTourFilters() {
  const searchInput = document.getElementById('tour-search-input');
  const diffSelect = document.getElementById('filter-difficulty');
  const durSelect = document.getElementById('filter-duration');
  const sortSelect = document.getElementById('filter-sort');

  if (searchInput) searchInput.value = '';
  if (diffSelect) diffSelect.value = 'all';
  if (durSelect) durSelect.value = 'all';
  if (sortSelect) sortSelect.value = 'popular';

  searchKeyword = '';
  currentDifficulty = 'all';
  currentDuration = 'all';
  currentSort = 'popular';
  showAllTours = false;

  const titleEl = document.getElementById('section-tour-title');
  if (titleEl) titleEl.textContent = 'Tour Nổi Bật';

  filterByCategory('all');
}
window.resetTourFilters = resetTourFilters;

// ==========================================
// 10. TOUR PAGES: every tour has its own page (tours/<slug>.html, built by build_tour_pages.py)
// ==========================================
function tourPageUrl(tourId, hash = '') {
  const tour = TOURS_DATA.find(t => t.id === tourId);
  return tour ? `tours/${tour.slug}.html${hash}` : '#tours-section';
}

function openTourDetailModal(tourId, initialTab = 1) {
  location.href = tourPageUrl(tourId, initialTab === 2 ? '#about' : '');
}

function openSmartBookingModal(tourId) {
  location.href = tourPageUrl(tourId, '#booking');
}

// ==========================================
// 12. WISHLIST & DRAWER SYSTEM
// ==========================================
function toggleWishlist(tourId, event) {
  if (event) event.stopPropagation();

  if (wishlist.has(tourId)) {
    wishlist.delete(tourId);
    showToast('Đã xóa khỏi danh sách', 'Đã bỏ lưu hành trình này.', 'info');
  } else {
    wishlist.add(tourId);
    showToast('Đã lưu yêu thích ❤️', 'Hành trình đã được thêm vào danh sách lưu!', 'success');
  }

  try {
    localStorage.setItem('dicunggio_wishlist', JSON.stringify([...wishlist]));
  } catch (e) {}

  updateWishlistBadges();
  renderTours();
  if (!document.getElementById('wishlist-drawer')?.classList.contains('translate-x-full')) openWishlistDrawer();
}

function updateWishlistBadges() {
  const badgeCountEls = document.querySelectorAll('.wishlist-counter-badge');
  const count = wishlist.size;

  badgeCountEls.forEach(el => {
    el.textContent = count;
    if (count > 0) {
      el.classList.remove('hidden');
    } else {
      el.classList.add('hidden');
    }
  });
}

window.openWishlistDrawer = function() {
  const drawer = document.getElementById('wishlist-drawer');
  const list = document.getElementById('wishlist-items-container');
  if (!drawer || !list) return;

  const likedTours = TOURS_DATA.filter(t => wishlist.has(t.id));

  if (likedTours.length === 0) {
    list.innerHTML = `
      <div class="py-12 text-center text-gray-400 space-y-3">
        <i data-lucide="heart-off" class="w-12 h-12 mx-auto stroke-1"></i>
        <p class="text-xs">Bạn chưa lưu tour nào vào danh sách yêu thích.</p>
        <button onclick="closeWishlistDrawer()" class="px-4 py-2 rounded-full bg-forest text-white text-xs font-bold hover:bg-forest/90">
          Khám phá tour ngay
        </button>
      </div>
    `;
  } else {
    list.innerHTML = likedTours.map(t => `
      <div class="flex items-center gap-3 p-3 bg-gray-50 rounded-2xl border border-gray-100 relative group">
        <img src="${t.image}" alt="${t.title}" class="w-16 h-16 rounded-xl object-cover shrink-0" />
        <div class="flex-1 min-w-0">
          <h5 class="font-bold text-xs text-gray-900 truncate">${t.title}</h5>
          <span class="text-[10px] text-gray-500 block">${t.location} • ${t.duration}</span>
          <span class="text-xs font-black text-forest mt-0.5 block">${t.price}</span>
        </div>
        <div class="flex flex-col gap-1 shrink-0">
          <button 
            type="button" 
            onclick="openTourDetailModal(${t.id}); closeWishlistDrawer();" 
            class="p-1.5 rounded-lg bg-white border border-gray-200 text-forest hover:bg-forest hover:text-white transition-colors"
            title="Xem chi tiết"
          >
            <i data-lucide="eye" class="w-3.5 h-3.5"></i>
          </button>
          <button 
            type="button" 
            onclick="toggleWishlist(${t.id})" 
            class="p-1.5 rounded-lg bg-white border border-gray-200 text-red-500 hover:bg-red-50 transition-colors"
            title="Bỏ thích"
          >
            <i data-lucide="trash-2" class="w-3.5 h-3.5"></i>
          </button>
        </div>
      </div>
    `).join('');
  }

  drawer.classList.remove('translate-x-full');
  document.getElementById('drawer-overlay')?.classList.remove('hidden');
  initLucideIcons();
};

window.closeWishlistDrawer = function() {
  document.getElementById('wishlist-drawer')?.classList.add('translate-x-full');
  document.getElementById('drawer-overlay')?.classList.add('hidden');
};

// ==========================================
// 13. SEARCH OVERLAY & REAL-TIME FILTER
// ==========================================
window.openSearchModal = function() {
  const modal = document.getElementById('search-modal');
  const input = document.getElementById('search-modal-input');
  if (modal) {
    modal.classList.remove('hidden');
    if (input) {
      input.focus();
      input.value = '';
      renderSearchResults('');
    }
  }
};

window.closeSearchModal = function() {
  const modal = document.getElementById('search-modal');
  if (modal) modal.classList.add('hidden');
};

window.handleLiveSearch = function(query) {
  renderSearchResults(query.trim());
};

// Lowercase and strip Vietnamese accents so "ta xua" finds "Tà Xùa".
function foldText(s) {
  return String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/gi, 'd').toLowerCase();
}

function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
}

function renderSearchResults(q) {
  const container = document.getElementById('search-results-container');
  if (!container) return;

  if (!q) {
    container.innerHTML = `
      <div class="py-6 text-center text-xs text-gray-400">
        Nhập tên ngọn núi hoặc địa danh (vd: Yên Tử, Tà Xùa, Kỳ Quan San, Cúc Phương...)
      </div>
    `;
    return;
  }

  const fq = foldText(q);
  const results = TOURS_DATA.filter(t => foldText([t.title, t.location, t.description, t.code].join(' ')).includes(fq));

  if (results.length === 0) {
    container.innerHTML = `
      <div class="py-8 text-center text-xs text-gray-500">
        Không tìm thấy hành trình nào với từ khóa "<strong>${escapeHtml(q)}</strong>".
      </div>
    `;
  } else {
    container.innerHTML = results.map(t => `
      <a 
        href="tours/${t.slug}.html"
        class="flex items-center gap-3 p-2.5 rounded-xl hover:bg-emerald-50/70 transition-colors cursor-pointer border-b border-gray-100 last:border-0"
      >
        <img src="${t.image}" alt="${t.title}" class="w-12 h-12 rounded-lg object-cover shrink-0" />
        <div class="flex-1 min-w-0">
          <div class="flex items-center gap-1.5">
            <span class="text-[9px] font-extrabold px-1.5 py-0.2 rounded bg-emerald-100 text-forest">${t.code}</span>
            <h5 class="font-bold text-xs text-gray-900 truncate">${t.title}</h5>
          </div>
          <span class="text-[11px] text-gray-500 truncate block mt-0.5">${t.location} • ${t.duration}</span>
        </div>
        <span class="text-xs font-black text-forest shrink-0">${t.price}</span>
      </a>
    `).join('');
  }
}

// ==========================================
// 15. REVIEWS & TESTIMONIALS MODAL
// ==========================================
window.openReviewsModal = function() {
  const modal = document.getElementById('reviews-modal');
  const container = document.getElementById('reviews-list-container');
  if (!modal || !container) return;

  container.innerHTML = TESTIMONIALS_DATA.map(rev => `
    <div class="p-4 bg-gray-50/80 rounded-2xl border border-gray-100 space-y-2">
      <div class="flex items-center justify-between">
        <div class="flex items-center gap-2.5">
          <img src="${rev.avatar}" alt="${rev.name}" class="w-9 h-9 rounded-full object-cover border border-emerald-100 shadow-2xs" />
          <div>
            <h5 class="font-bold text-xs text-gray-900 leading-tight">${rev.name}</h5>
            <span class="text-[10px] text-forest font-medium flex items-center gap-1.5 flex-wrap">
              <span>${rev.role}</span>
              <span class="inline-flex items-center gap-0.5 text-[9.5px] font-bold text-emerald-700 bg-emerald-50 px-1.5 py-0.2 rounded-full border border-emerald-200">
                <i data-lucide="badge-check" class="w-3 h-3 text-emerald-600"></i>
                <span>✓ Đã hoàn thành chặng</span>
              </span>
            </span>
          </div>
        </div>
        <div class="flex text-amber-400">
          ${Array(rev.rating).fill('<i data-lucide="star" class="w-3 h-3 fill-amber-400 text-amber-400"></i>').join('')}
        </div>
      </div>
      <p class="text-xs text-gray-700 italic leading-relaxed">${rev.comment}</p>
      <span class="text-[10px] text-gray-400 block text-right">${rev.date}</span>
    </div>
  `).join('');

  modal.classList.remove('hidden');
  document.body.style.overflow = 'hidden';
  initLucideIcons();
};

window.closeReviewsModal = function() {
  const modal = document.getElementById('reviews-modal');
  if (modal) {
    modal.classList.add('hidden');
    document.body.style.overflow = '';
  }
};

// ==========================================
// 16. TOAST NOTIFICATION UTILITY
// ==========================================
function showToast(title, message, type = 'info') {
  const toast = document.createElement('div');
  toast.className = `fixed bottom-5 right-5 z-50 max-w-sm w-full p-4 rounded-2xl bg-white shadow-2xl border border-gray-100 flex items-start gap-3 transform translate-y-10 opacity-0 transition-all duration-300 pointer-events-auto`;

  let iconHtml = '<i data-lucide="info" class="w-5 h-5 text-forest shrink-0 mt-0.5"></i>';
  if (type === 'success') {
    iconHtml = '<i data-lucide="check-circle-2" class="w-5 h-5 text-emerald-600 shrink-0 mt-0.5"></i>';
  } else if (type === 'error') {
    iconHtml = '<i data-lucide="alert-circle" class="w-5 h-5 text-red-500 shrink-0 mt-0.5"></i>';
  }

  toast.innerHTML = `
    ${iconHtml}
    <div class="flex-1 min-w-0">
      <h6 class="font-bold text-xs text-gray-900">${title}</h6>
      <p class="text-xs text-gray-500 mt-0.5">${message}</p>
    </div>
    <button onclick="this.parentElement.remove()" class="text-gray-400 hover:text-gray-600 p-1">
      <i data-lucide="x" class="w-4 h-4"></i>
    </button>
  `;

  document.body.appendChild(toast);
  initLucideIcons();

  setTimeout(() => {
    toast.classList.remove('translate-y-10', 'opacity-0');
  }, 50);

  setTimeout(() => {
    toast.classList.add('translate-y-10', 'opacity-0');
    setTimeout(() => toast.remove(), 300);
  }, 3500);
}

// ==========================================
// 17. SCROLL OBSERVERS & INTERACTIONS
// ==========================================
function setupScrollReveal() {
  const elements = document.querySelectorAll('.reveal-on-scroll');
  if (!elements.length) return;

  const reveal = (el) => {
    if (!el) return;
    el.classList.add('revealed');
    el.classList.add('visible');
  };

  if (!('IntersectionObserver' in window)) {
    elements.forEach(reveal);
    return;
  }

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        reveal(entry.target);
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.05, rootMargin: '0px 0px 100px 0px' });

  elements.forEach(el => {
    const rect = el.getBoundingClientRect();
    const hash = window.location.hash ? window.location.hash.substring(1) : '';
    if (rect.top < window.innerHeight + 150 || (hash && el.id === hash)) {
      reveal(el);
    } else {
      observer.observe(el);
    }
  });

  // Guarantee reveal after 500ms
  setTimeout(() => {
    elements.forEach(reveal);
  }, 500);

  // Hash navigation listener
  window.addEventListener('hashchange', () => {
    const activeHash = window.location.hash ? window.location.hash.substring(1) : '';
    if (activeHash) {
      const target = document.getElementById(activeHash);
      if (target) reveal(target);
    }
  });
}

function setupScrollSpy() {
  const sections = document.querySelectorAll('section[id], main[id]');
  const navLinks = document.querySelectorAll('.nav-link');

  window.addEventListener('scroll', () => {
    let current = '';
    const scrollPos = window.scrollY + 200;

    sections.forEach(section => {
      const sectionTop = section.offsetTop;
      const sectionHeight = section.offsetHeight;
      if (scrollPos >= sectionTop && scrollPos < sectionTop + sectionHeight) {
        current = section.getAttribute('id');
      }
    });

    navLinks.forEach(link => {
      const href = link.getAttribute('href');
      if (href && href.startsWith('#')) {
        const targetId = href.substring(1);
        if (targetId === current) {
          link.classList.add('active');
        } else {
          link.classList.remove('active');
        }
      }
    });
  });
}

// ==========================================
// 18. POLICY MODAL CONTROLLER
// ==========================================
window.openPolicyModal = function() {
  const modal = document.getElementById('policy-modal');
  if (modal) {
    modal.classList.remove('hidden');
    document.body.style.overflow = 'hidden';
    initLucideIcons();
  }
};

window.closePolicyModal = function() {
  const modal = document.getElementById('policy-modal');
  if (modal) {
    modal.classList.add('hidden');
    document.body.style.overflow = '';
  }
};
