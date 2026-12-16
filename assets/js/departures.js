// Upcoming departures (dd/mm/yyyy), computed from today so the site never lists a trip in the past.
// Weekly tours ("Thứ 7 - Chủ Nhật hàng tuần") start on the first weekday named; "Hàng ngày" runs every day;
// anything else (e.g. charity trips) falls back to the fixed departureDates still ahead.
function upcomingDepartures(tour, count = 4) {
  const today = new Date();
  today.setHours(0, 0, 0, 0);
  const freq = tour.departureFrequency || '';
  const weekday = freq.match(/Thứ (\d)/);
  const daily = /hàng ngày/i.test(freq);
  if (!weekday && !daily) {
    return (tour.departureDates || []).filter((s) => parseVnDate(s) >= today).slice(0, count);
  }
  const out = [];
  for (const d = new Date(today); out.length < count;) {
    d.setDate(d.getDate() + 1);
    if (daily || d.getDay() === Number(weekday[1]) - 1) out.push(formatVnDate(d));
  }
  return out;
}

function parseVnDate(s) {
  const [d, m, y] = s.split('/').map(Number);
  return new Date(y, m - 1, d);
}

function formatVnDate(d) {
  return `${String(d.getDate()).padStart(2, '0')}/${String(d.getMonth() + 1).padStart(2, '0')}/${d.getFullYear()}`;
}
