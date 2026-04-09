import React, { useState } from 'react';
import { ChevronDown, ChevronRight, Calculator, Clock, Gem, Package, Info, Share2, Plus, ArrowRight } from 'lucide-react';

// Data simulasi dengan kedalaman resep bertingkat
const MOCK_RECIPE_TREE = {
  name: "Clouds",
  rarity: 35,
  level: 3,
  seeds_input: 100,
  seeds_output: 108,
  ingredients: [
    {
      name: "Cloudstone Block",
      rarity: 22,
      level: 2,
      seeds_input: 100,
      seeds_output: 115,
      ingredients: [
        { 
          name: "Aqua Block", 
          rarity: 12, level: 1, seeds_input: 100, seeds_output: 140, 
          ingredients: [
             { name: "Dirt", rarity: 1, level: 0, seeds_input: 200, seeds_output: 450, ingredients: [] },
             { name: "Glass", rarity: 10, level: 0, seeds_input: 100, seeds_output: 120, ingredients: [] }
          ] 
        },
        { name: "Cave Background", rarity: 1, level: 0, seeds_input: 200, seeds_output: 420, ingredients: [] }
      ]
    },
    {
      name: "Glass Block",
      rarity: 10,
      level: 1,
      seeds_input: 100,
      seeds_output: 130,
      ingredients: [
        { name: "Rock", rarity: 2, level: 0, seeds_input: 200, seeds_output: 380, ingredients: [] },
        { name: "Sand", rarity: 2, level: 0, seeds_input: 200, seeds_output: 390, ingredients: [] }
      ]
    }
  ]
};

const SeedCard = ({ item, isRoot = false, depth = 0 }) => {
  const [isOpen, setIsOpen] = useState(true);
  
  // Indentasi adaptif: sangat kecil di mobile, standar di desktop
  const indentClass = !isRoot ? (depth > 2 ? 'ml-2 sm:ml-4' : 'ml-4 sm:ml-6') : '';
  
  const getLevelStyle = (level) => {
    if (level === 0) return "border-slate-200 bg-white";
    if (level === 1) return "border-blue-200 bg-blue-50/20";
    if (level === 2) return "border-indigo-300 bg-indigo-50/30";
    return "border-purple-400 bg-purple-50/40";
  };

  return (
    <div className={`flex flex-col ${indentClass} mt-2 relative`}>
      {/* Connector Garis */}
      {!isRoot && (
        <div className="absolute -left-3 sm:-left-4 top-0 bottom-0 w-px bg-slate-200">
           <div className="absolute top-5 left-0 w-3 sm:w-4 h-px bg-slate-200"></div>
        </div>
      )}

      <div className={`group border rounded-xl transition-all shadow-sm hover:shadow-md ${getLevelStyle(item.level)}`}>
        <div className="flex flex-col sm:flex-row sm:items-center p-3 gap-2">
          
          {/* Header Bar: Nama & Toggle */}
          <div className="flex items-center justify-between w-full sm:w-auto sm:flex-1 min-w-0">
            <div className="flex items-center gap-2">
              <button 
                onClick={() => setIsOpen(!isOpen)} 
                className={`p-1.5 rounded-lg hover:bg-slate-200 transition-colors bg-slate-100/50 ${item.ingredients.length === 0 ? 'invisible' : ''}`}
              >
                {isOpen ? <ChevronDown size={14} /> : <ChevronRight size={14} />}
              </button>
              <div className="flex flex-col">
                <span className="font-bold text-slate-800 text-sm truncate uppercase tracking-tight">
                  {item.name}
                </span>
                <span className="text-[9px] text-slate-400 font-mono">
                  RARITY: {item.rarity}
                </span>
              </div>
            </div>
            <button className="sm:hidden p-1 text-slate-300">
              <Info size={14} />
            </button>
          </div>

          {/* Seed Data: Input & Output */}
          <div className="flex items-center justify-between sm:justify-end gap-2 bg-white/80 p-2 sm:p-1 rounded-lg border border-slate-100 sm:border-transparent">
            <div className="flex items-center gap-2">
              <span className="text-[10px] text-slate-400 font-black uppercase">In</span>
              <input 
                type="number" 
                defaultValue={item.seeds_input}
                className="w-16 sm:w-20 bg-white border border-slate-200 rounded-md px-2 py-1 text-xs font-bold text-slate-700 focus:ring-2 focus:ring-indigo-400 outline-none"
              />
            </div>
            
            <ArrowRight size={12} className="text-slate-300 mx-1" />

            <div className="flex items-center gap-2 min-w-[60px] justify-end">
              <span className="text-[10px] text-slate-400 font-black uppercase">Out</span>
              <span className="text-sm font-black text-emerald-600">
                {item.seeds_output}
              </span>
            </div>
          </div>
        </div>
      </div>

      {/* Recursive Children */}
      {isOpen && item.ingredients && item.ingredients.length > 0 && (
        <div className="flex flex-col">
          {item.ingredients.map((ing, idx) => (
            <SeedCard key={idx} item={ing} depth={depth + 1} />
          ))}
        </div>
      )}
    </div>
  );
};

const SummaryDashboard = () => {
  return (
    <div className="fixed bottom-0 left-0 right-0 sm:bottom-4 sm:left-1/2 sm:-translate-x-1/2 w-full sm:w-[95%] sm:max-w-2xl bg-slate-900/95 text-white p-4 sm:rounded-2xl shadow-2xl flex flex-col sm:flex-row items-center justify-between gap-4 border-t sm:border border-white/10 backdrop-blur-md z-50">
      <div className="grid grid-cols-3 sm:flex gap-4 sm:gap-8 w-full sm:w-auto px-2">
        <div className="flex items-center gap-2 justify-center sm:justify-start">
          <Gem size={16} className="text-amber-400" />
          <div>
            <p className="text-[9px] text-slate-400 font-bold uppercase leading-none mb-1">Gems</p>
            <p className="text-xs font-black">42.5K</p>
          </div>
        </div>
        
        <div className="flex items-center gap-2 justify-center sm:justify-start border-x border-slate-800 sm:border-none px-4 sm:px-0">
          <Clock size={16} className="text-sky-400" />
          <div>
            <p className="text-[9px] text-slate-400 font-bold uppercase leading-none mb-1">Time</p>
            <p className="text-xs font-bold">12h 30m</p>
          </div>
        </div>

        <div className="flex items-center gap-2 justify-center sm:justify-start">
          <Package size={16} className="text-emerald-400" />
          <div>
            <p className="text-[9px] text-slate-400 font-bold uppercase leading-none mb-1">Blocks</p>
            <p className="text-xs font-bold">1.2K</p>
          </div>
        </div>
      </div>

      <button className="w-full sm:w-auto bg-indigo-600 hover:bg-indigo-500 text-white py-3 sm:py-2 px-6 rounded-xl font-bold text-xs flex items-center justify-center gap-2 transition-all active:scale-95 shadow-lg shadow-indigo-600/20">
        <Calculator size={16} />
        HITUNG TOTAL
      </button>
    </div>
  );
};

export default function App() {
  return (
    <div className="min-h-screen bg-slate-50 p-4 sm:p-8 pb-40 sm:pb-32 font-sans selection:bg-indigo-100">
      <div className="max-w-2xl mx-auto">
        <header className="mb-8 flex justify-between items-center">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 bg-indigo-600 rounded-xl flex items-center justify-center shadow-lg shadow-indigo-200">
              <div className="w-4 h-4 bg-white rotate-45 rounded-sm"></div>
            </div>
            <div>
              <h1 className="text-xl font-black tracking-tight text-slate-900 leading-none mb-1">GROWPLANNER</h1>
              <p className="text-[10px] text-slate-400 font-black uppercase tracking-widest">Aliran Benih v3.0</p>
            </div>
          </div>
          <button className="p-2.5 text-slate-400 bg-white hover:text-indigo-600 rounded-xl shadow-sm border border-slate-200 transition-all">
            <Share2 size={18} />
          </button>
        </header>

        <main className="bg-white/40 border border-white rounded-[2rem] p-4 sm:p-8 shadow-inner relative overflow-hidden">
          <div className="absolute top-0 right-0 w-32 h-32 bg-indigo-50 rounded-full -mr-16 -mt-16 blur-3xl opacity-50"></div>
          
          <div className="flex items-center gap-2 text-[10px] font-black text-slate-400 uppercase tracking-[0.2em] mb-6 px-1">
            <Plus size={12} className="text-indigo-500" /> Struktur Resep Aktif
          </div>

          <div className="relative">
            <SeedCard item={MOCK_RECIPE_TREE} isRoot={true} />
          </div>
        </main>
      </div>

      <SummaryDashboard />
    </div>
  );
}