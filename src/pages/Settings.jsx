import React from 'react';
import { Sun, Moon } from 'lucide-react';

const Settings = () => {
  const [dark, setDark] = React.useState(document.documentElement.classList.contains('dark'));
  React.useEffect(() => {
    document.documentElement.classList.toggle('dark', dark);
  }, [dark]);

  return (
    <div className="space-y-6">
      <h2 className="text-2xl font-semibold text-slate-900 dark:text-white">Settings</h2>
      <div className="flex items-center gap-4">
        <span className="text-slate-700 dark:text-slate-300">Dark Mode</span>
        <button onClick={() => setDark(d => !d)} className="p-2 rounded-lg text-slate-500 hover:bg-slate-100 dark:hover:bg-slate-700 transition-colors">
          {dark ? <Sun size={18} /> : <Moon size={18} />}
        </button>
      </div>
    </div>
  );
};

export default Settings;