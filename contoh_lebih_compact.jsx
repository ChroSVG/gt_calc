import React, { useState } from 'react';
import { ChevronDown, ChevronRight, Calculator, Clock, Gem, Package, Info, Share2, Plus, ArrowRight } from 'lucide-react';

// Simulasi Data dengan kedalaman lebih banyak untuk pengujian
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
  
  // Mengurangi indentasi pada kedalaman yang sangat dalam agar tidak keluar layar
  const indentClass = !isRoot ? (depth > 3 ? 'ml-2' : 'ml-5') : '';
  
  const getLevelStyle = (level) => {
    if (level === 0) return "border-slate-200 bg-white shadow-sm";
    if (level === 1) return "border-blue-200 bg-blue-50/20";
    if (level === 2) return "border-indigo-300 bg-indigo-50/30";
    return "border-purple-400 bg-purple-50/40";
  };

  return (
    <div className={`flex flex-col ${indentClass} mt-1.5 relative`}>
      {/* Connector Garis halus */}
      {!isRoot && (
        <div className="absolute -left-3 top-0 bottom-0 w-px bg-slate-200">
           <div className="absolute top-4 left-0 w-3 h-px bg-slate-200"></div>
        </div>
      )}

      <div className={`group border rounded-md transition-all ${getLevelStyle(item.level)}`}>
        <div className="flex items-center p-1.5 px-2 gap-2">
          {/* Tombol Buka/Tutup */}
          <button 
            onClick={() => setIsOpen(!isOpen)} 
            className={`p-0.5 rounded hover:bg-slate-200 transition-colors ${item.ingredients.length === 0 ? 'invisible' : ''}`}
          >
            {isOpen ? <ChevronDown size={12} /> : <ChevronRight size={12} />}
          </button>

          {/* Nama Item & Rarity */}
          <div className="flex-1 min-w-0 flex items-center gap-2">
            <span className="font-bold text-slate-700 text-xs truncate uppercase tracking-tight">
              {item.name}
            </span>
            <span className="hidden sm:inline-block text-[8px] font-mono px-1 bg-white border border-slate-200 text-slate-400 rounded">
              R{item.rarity}
            </span>
          </div>

          {/* Input & Output ringkas dalam satu baris */}
          <div className="flex items-center gap-1 sm:gap-3">
            <div className="flex items-center gap-1">
              <span className="text-[9px] text-slate-400 font-bold uppercase">In</span>
              <input 
                type="number" 
                defaultValue={item.seeds_input}
                className="w-12 sm:w-16 bg-white border border-slate-100 rounded px-1 py-0.5 text-[11px] font-bold text-slate-600 focus:ring-1 focus:ring-indigo-400 outline-none"
              />
            </div>
            
            <ArrowRight size={10} className="text-slate-300" />

            <div className="flex items-center gap-1 pr-1">
              <span className="text-[9px] text-slate-400 font-bold uppercase">Out</span>
              <span className="text-[11px] font-extrabold text-emerald-600 min-w-[30px] text-right">
                {item.seeds_output}
              </span>
            </div>
          </div>
        </div>
      </div>

      {/* Anak Resep (Recursive) */}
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
    <div className="fixed bottom-4 left-1/2 -translate-x-1/2 w-[95%] max-w-2xl bg-slate-900/95 text-white p-3 rounded-2xl shadow-2xl flex items-center justify-between gap-4 border border-white/10 backdrop-blur-sm">
      <div className="flex gap-4 sm:gap-6 ml-2">
        <div className="flex items-center gap-2">
          <Gem size={14} className="text-amber-400" />
          <div className="hidden sm:block">
            <p className="text-[8px] text-slate-400 font-bold uppercase leading-none">Total Gems</p>
            <p className="text-xs font-black">42.5K</p>
          </div>
          <p className="sm:hidden text-xs font-bold text-amber-400">42K</p>
        </div>
        
        <div className="flex items-center gap-2">
          <Clock size={14} className="text-sky-400" />
          <div className="hidden sm:block">
            <p className="text-[8px] text-slate-400 font-bold uppercase leading-none">Time</p>
            <p className="text-xs font-bold">12h 30m</p>
          </div>
          <p className="sm:hidden text-xs font-bold text-sky-400">12h</p>
        </div>

        <div className="flex items-center gap-2">
          <Package size={14} className="text-emerald-400" />
          <div className="hidden sm:block">
            <p className="text-[8px] text-slate-400 font-bold uppercase leading-none">Blocks</p>
            <p className="text-xs font-bold">1.2K</p>
          </div>
          <p className="sm:hidden text-xs font-bold text-emerald-400">1K</p>
        </div>
      </div>

      <button className="bg-indigo-600 hover:bg-indigo-500 text-white px-4 py-1.5 rounded-xl font-bold text-[11px] flex items-center gap-2 transition-all active:scale-95">
        <Calculator size={14} />
        Update
      </button>
    </div>
  );
};

export default function App() {
  return (
    <div className="min-h-screen bg-slate-50 p-3 sm:p-6 pb-24">
      <div className="max-w-2xl mx-auto">
        <header className="mb-6 flex justify-between items-center px-1">
          <div>
            <h1 className="text-lg font-black tracking-tighter text-slate-800 flex items-center gap-2">
              <div className="w-5 h-5 bg-indigo-600 rounded flex items-center justify-center">
                <div className="w-2 h-2 bg-white rotate-45"></div>
              </div>
              GROWPLANNER
            </h1>
            <p className="text-[10px] text-slate-400 font-bold uppercase tracking-wider">Visualisasi Aliran Benih</p>
          </div>
          <button className="p-2 text-slate-400 hover:bg-white rounded-full transition-all">
            <Share2 size={16} />
          </button>
        </header>

        <div className="bg-white/70 border border-white rounded-3xl p-4 sm:p-6 shadow-sm">
          <div className="flex items-center gap-2 text-[10px] font-black text-slate-400 uppercase tracking-[0.2em] mb-4">
            <Plus size={10} /> Pohon Resep
          </div>
          <SeedCard item={MOCK_RECIPE_TREE} isRoot={true} />
        </div>
      </div>

      <SummaryDashboard />
    </div>
  );
}