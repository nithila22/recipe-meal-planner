import React from 'react';

const Pagination = ({ page, totalPages, onPageChange }) => (
  <div className="flex items-center gap-2 mt-4">
    <button
      onClick={() => onPageChange(page - 1)}
      disabled={page <= 1}
      className="px-3 py-1 rounded bg-rose-600 text-white disabled:opacity-50"
    >
      Prev
    </button>
    <span className="text-sm text-slate-700 dark:text-slate-300">Page {page} of {totalPages}</span>
    <button
      onClick={() => onPageChange(page + 1)}
      disabled={page >= totalPages}
      className="px-3 py-1 rounded bg-rose-600 text-white disabled:opacity-50"
    >
      Next
    </button>
  </div>
);

export default Pagination;