document.addEventListener('DOMContentLoaded', () => {
  const markAllBtn = document.getElementById('markAllBtn');
  const clearCompletedBtn = document.getElementById('clearCompletedBtn');

  markAllBtn?.addEventListener('click', async () => {
    const items = document.querySelectorAll('.todo-item:not(.done)');
    for (const el of items) {
      const id = el.dataset.id;
      if (!id) continue;
      await fetch(`/done/${id}`);
    }
    location.reload();
  });

  clearCompletedBtn?.addEventListener('click', async () => {
    const items = document.querySelectorAll('.todo-item.done');
    if (items.length === 0) return;
    if (!confirm('Delete all completed todos?')) return;
    for (const el of items) {
      const id = el.dataset.id;
      if (!id) continue;
      await fetch(`/delete/${id}`);
    }
    location.reload();
  });
});