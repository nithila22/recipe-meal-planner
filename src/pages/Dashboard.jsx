import React from 'react';
import API from '../api.js';
import StatCard from '../components/StatCard.jsx';
import ListItemCard from '../components/ListItemCard.jsx';
import LoadingSkeleton from '../components/LoadingSkeleton.jsx';
import Toast from '../components/Toast.jsx';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { ShoppingCart, Package, Calendar, Star } from 'lucide-react';

const Dashboard = () => {
  const [stats, setStats] = React.useState(null);
  const [recent, setRecent] = React.useState([]);
  const [loading, setLoading] = React.useState(true);
  const [toast, setToast] = React.useState(null);

  React.useEffect(() => {
    const fetchData = async () => {
      try {
        const res = await API.get('/stats/summary');
        setStats(res.data);
        // Example recent items - replace with real API when available
        setRecent([
          { id: 1, title: 'Spaghetti Bolognese', subtitle: 'Italian', amount: '+$0' },
          { id: 2, title: 'Chicken Curry', subtitle: 'Indian', amount: '+$0' },
          { id: 3, title: 'Sushi Roll', subtitle: 'Japanese', amount: '+$0' },
          { id: 4, title: 'Tacos', subtitle: 'Mexican', amount: '+$0' },
          { id: 5, title: 'Greek Salad', subtitle: 'Greek', amount: '+$0' },
        ]);
      } catch (err) {
        setToast({ msg: 'Failed to load dashboard.', type: 'error' });
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  const chartData = [
    { month: 'Jan', total: 840 },
    { month: 'Feb', total: 720 },
    { month: 'Mar', total: 1100 },
    { month: 'Apr', total: 890 },
    { month: 'May', total: 1240 },
    { month: 'Jun', total: 980 },
  ];

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h2 className="text-2xl font-semibold text-slate-900 dark:text-white">Welcome back, Chef!</h2>
        <p className="text-sm text-slate-500 dark:text-slate-400">{new Date().toLocaleDateString()}</p>
      </div>
      {loading ? (
        <LoadingSkeleton rows={4} />
      ) : (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <StatCard label="Users" value={stats?.users || 0} change={12} icon={Package} />
          <StatCard label="Recipes" value={stats?.recipes || 0} change={8} icon={ShoppingCart} />
          <StatCard label="Meal Plans" value={stats?.meal_plans || 0} change={5} icon={Calendar} />
          <StatCard label="Favorites" value={stats?.favorites || 0} change={15} icon={Star} />
        </div>
      )}
      <div className="bg-white dark:bg-slate-800 rounded-xl border border-slate-100 dark:border-slate-700 p-5">
        <h3 className="font-semibold text-slate-900 dark:text-white mb-4">Monthly Overview</h3>
        <ResponsiveContainer width="100%" height={240}>
          <AreaChart data={chartData}>
            <defs>
              <linearGradient id="colorTotal" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#f43f5e" stopOpacity={0.15} />
                <stop offset="95%" stopColor="#fb7185" stopOpacity={0} />
              </linearGradient>
            </defs>
            <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
            <XAxis dataKey="month" tick={{ fontSize: 12, fill: '#94a3b8' }} axisLine={false} tickLine={false} />
            <YAxis tick={{ fontSize: 12, fill: '#94a3b8' }} axisLine={false} tickLine={false} />
            <Tooltip contentStyle={{ background: '#1e293b', border: 'none', borderRadius: '8px', color: '#f1f5f9' }} />
            <Area type="monotone" dataKey="total" stroke="#f43f5e" strokeWidth={2} fill="url(#colorTotal)" />
          </AreaChart>
        </ResponsiveContainer>
      </div>
      <div>
        <h3 className="font-semibold text-slate-900 dark:text-white mb-4">Recent Recipes</h3>
        {loading ? (
          <LoadingSkeleton rows={5} />
        ) : (
          <div className="space-y-3">
            {recent.map(item => (
              <ListItemCard key={item.id} title={item.title} subtitle={item.subtitle} amount={item.amount} />
            ))}
          </div>
        )}
      </div>
      <Toast toast={toast} />
    </div>
  );
};

export default Dashboard;