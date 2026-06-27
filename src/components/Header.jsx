import React from 'react';
import { Sun, Moon } from 'lucide-react';

const Header = () => {
  const [dark, setDark] = React.useState(document.documentElement.classList.contains('dark'));
  React.useEffect(() => {
    document.documentElement.classList.toggle('dark', dark);
  }, [dark]);
  return (
    <header className="flex items-center justify-between px-6 py-4 border-b border-slate-100 dark:border-slate-700 bg-white dark:bg-slate-800">
      <h1 className="text-xl font-semibold text-slate-900 dark:text-white">MealMate</h1>
      <button onClick={() => setDark(d => !d)} className="p-2 rounded-lg text-slate-500 hover:bg-slate-100 dark:hover:bg-slate-700 transition-colors">
        {dark ? <Sun size={18} /> : <Moon size={18} />}
      </button>
    </header>
  );
};

export default Header;