(function () {
  const CONDITIONS = [
    { name: 'Sunny',         icon: '☀',  orb1: '#f97316', orb2: '#ef4444', base: '#1a0800' },
    { name: 'Rainy',         icon: '🌧', orb1: '#6366f1', orb2: '#06b6d4', base: '#05080f' },
    { name: 'Cloudy',        icon: '☁',  orb1: '#3b82f6', orb2: '#6366f1', base: '#060a14' },
    { name: 'Snow',          icon: '❄',  orb1: '#38bdf8', orb2: '#a5f3fc', base: '#030d14' },
    { name: 'Hazy',          icon: '🌫', orb1: '#f59e0b', orb2: '#fb923c', base: '#120900' },
    { name: 'Storm',         icon: '⛈', orb1: '#7c3aed', orb2: '#4338ca', base: '#080210' },
    { name: 'Mostly Cloudy', icon: '⛅', orb1: '#2563eb', orb2: '#7c3aed', base: '#04080f' },
    { name: 'Heavy Rain',    icon: '🌩', orb1: '#8b5cf6', orb2: '#3b82f6', base: '#06020e' },
  ];

  const DAYS   = ['SUN','MON','TUE','WED','THU','FRI','SAT'];
  const FICONS = ['☀','⛅','☁','🌧','❄','🌩','🌫'];

  function rnd(min, max) { return Math.floor(Math.random() * (max - min + 1)) + min; }
  function pad(n) { return String(n).padStart(2, '0'); }

  function fakeTime() {
    return `${pad(rnd(0,23))}:${pad(rnd(0,59))}`;
  }
  function fakeDate() {
    const now = new Date();
    return `${DAYS[now.getDay()].slice(0,3)} ${pad(now.getMonth()+1)}-${pad(now.getDate())}`;
  }
  function forecast() {
    return Array.from({ length: 5 }, (_, i) => ({
      day:  DAYS[(new Date().getDay() + i + 1) % 7].slice(0,3),
      icon: FICONS[rnd(0, FICONS.length - 1)],
      temp: rnd(5, 38) + '°',
    }));
  }

  function buildCard(cityName) {
    const cond = CONDITIONS[rnd(0, CONDITIONS.length - 1)];
    const temp = rnd(0, 40);
    const hi   = temp + rnd(1, 5);
    const lo   = temp - rnd(1, 8);
    const fc   = forecast();

    return `
    <div class="ww-card" style="background:${cond.base}">
      <div class="ww-bg">
        <div class="ww-orb ww-orb1" style="background:${cond.orb1}"></div>
        <div class="ww-orb ww-orb2" style="background:${cond.orb2}"></div>
      </div>
      <div class="ww-glass">
        <div class="ww-row1">
          <div class="ww-condition">
            <span class="ww-icon">${cond.icon}</span>
            <span>${cond.name}</span>
          </div>
          <div class="ww-time-block">
            <div class="ww-time">${fakeTime()}</div>
            <div class="ww-date">${fakeDate()}</div>
          </div>
        </div>
        <div class="ww-temp">${temp}<sup>°</sup></div>
        <div class="ww-row3">
          <span class="ww-minmax">${hi}° / ${lo}°</span>
          <span class="ww-city">${cityName}</span>
        </div>
        <div class="ww-forecast">
          ${fc.map(f => `
          <div class="ww-day">
            <span class="ww-day-name">${f.day}</span>
            <span class="ww-day-icon">${f.icon}</span>
            <span class="ww-day-temp">${f.temp}</span>
          </div>`).join('')}
        </div>
      </div>
    </div>`;
  }

  document.addEventListener('DOMContentLoaded', function () {
    const container = document.getElementById('weather-widget');
    if (!container) return;
    container.innerHTML = buildCard(container.dataset.city || 'Unknown');
  });
})();
