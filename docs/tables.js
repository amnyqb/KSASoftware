/* Self-contained table sorting: no network, dependencies or HTML injection. */
'use strict';
const select = document.querySelector('#table-choice');
const sections = [...document.querySelectorAll('section[data-table]')];
function showTable(id) {
  for (const section of sections) section.hidden = section.id !== id;
  select.value = id;
  history.replaceState(null, '', '#' + id);
}
select.addEventListener('change', () => showTable(select.value));
for (const section of sections) {
  const table = section.querySelector('table');
  const body = table.tBodies[0];
  const input = section.querySelector('input');
  const rows = [...body.rows];
  const count = section.querySelector('.count');
  function filter() {
    const query = input.value.trim().toLocaleLowerCase();
    let shown = 0;
    for (const row of rows) {
      row.hidden = !row.textContent.toLocaleLowerCase().includes(query);
      shown += !row.hidden;
    }
    count.textContent = `${shown} of ${rows.length} rows shown`;
    section.querySelector('.empty').hidden = shown !== 0;
  }
  input.addEventListener('input', filter);
  const headers = [...table.tHead.rows[0].cells];
  for (const [column, th] of headers.entries()) {
    const button = th.querySelector('button');
    button.addEventListener('click', () => {
      const ascending = th.getAttribute('aria-sort') !== 'ascending';
      for (const h of headers) {
        h.setAttribute('aria-sort', 'none');
        h.querySelector('.direction').textContent = '↕';
      }
      th.setAttribute('aria-sort', ascending ? 'ascending' : 'descending');
      th.querySelector('.direction').textContent = ascending ? '↑' : '↓';
      const numeric = th.dataset.type === 'number';
      rows.sort((a,b) => {
        const av = a.cells[column].dataset.sort;
        const bv = b.cells[column].dataset.sort;
        if (av === '') return bv === '' ? Number(a.dataset.order)-Number(b.dataset.order) : 1;
        if (bv === '') return -1;
        const diff = numeric ? Number(av)-Number(bv) : av.localeCompare(bv, undefined, {numeric:true,sensitivity:'base'});
        return (ascending ? diff : -diff) || Number(a.dataset.order)-Number(b.dataset.order);
      });
      body.append(...rows);
      filter();
    });
  }
  filter();
}
const requested = location.hash.slice(1);
showTable(sections.some(s => s.id === requested) ? requested : sections[0].id);
