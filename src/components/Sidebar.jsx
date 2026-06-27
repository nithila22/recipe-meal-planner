import React from 'react';
import { NavLink } from 'react-router-dom';
import { LayoutDashboard, Package, Calendar, ShoppingCart, Star, Settings } from 'lucide-react';

const Sidebar = () => (
  <aside className="w-56 bg-rose-950 text-rose-100 flex flex-col px-3 py-4 fixed h-full">
    <div className="flex items-center gap-2 px-2 mb-6">
      <div className="w-7 h-7 rounded-lg bg-gradient-to-br from-rose-500 to-pink-500 flex items-center justify-center">
        <span className="text-white text-sm font-bold">A</span>
      </div>
      <span className="font-bold text-white text-sm">MealMate</span>
    </div>
    <nav className="flex-1 space-y-0.5">
      <NavLink to="/dashboard" className={({ isActive }) => `flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium transition-colors ${isActive ? 'bg-rose-700 text-white' : 'text-rose-300 hover:bg-rose-900 hover:text-white'}`}>
        <LayoutDashboard size={16} /> Dashboard
      </NavLink>
      <NavLink to="/recipes" className={({ isActive }) => `flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium transition-colors ${isActive ? 'bg-rose-700 text-white' : 'text-rose-300 hover:bg-rose-900 hover:text-white'}`}>
        <Package size={16} /> Recipes
      </NavLink>
      <NavLink to="/meal-plans" className={({ isActive }) => `flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium transition-colors ${isActive ? 'bg-rose-700 text-white' : 'text-rose-300 hover:bg-rose-900 hover:text-white'}`}>
        <Calendar size={16} /> Meal Plans
      </NavLink>
      <NavLink to="/shopping-lists" className={({ isActive }) => `flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium transition-colors ${isActive ? 'bg-rose-700 text-white' : 'text-rose-300 hover:bg-rose-900 hover:text-white'}`}>
        <ShoppingCart size={16} /> Shopping Lists
      </NavLink>
      <NavLink to="/favorites" className={({ isActive }) => `flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium transition-colors ${isActive ? 'bg-rose-700 text-white' : 'text-rose-300 hover:bg-rose-900 hover:text-white'}`}>
        <Star size={16} /> Favorites
      </NavLink>
      <NavLink to="/settings" className={({ isActive }) => `flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium transition-colors ${isActive ? 'bg-rose-700 text-white' : 'text-rose-300 hover:bg-rose-900 hover:text-white'}`}>
        <Settings size={16} /> Settings
      </NavLink>
    </nav>
  </aside>
);

export default Sidebar;