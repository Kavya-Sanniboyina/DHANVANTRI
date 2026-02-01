import { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  TrendingUp,
  Calendar,
  CheckCircle2,
  Circle,
  Flame,
  Droplets,
  Moon,
  Apple,
  Dumbbell,
  Plus,
  Save,
  X
} from 'lucide-react';
import { toast } from 'sonner';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

interface DailyLog {
  date: string;
  weight?: number;
  water: number;
  sleep: number;
  exercise: boolean;
  meditation: boolean;
  dietFollowed: boolean;
  mood: number;
}

interface ProgressTrackerProps {
  programDays: 30 | 90;
  startDate?: Date;
}

const STORAGE_KEY = 'ayurveda_wellness_logs';

const ProgressTracker = ({ programDays, startDate }: ProgressTrackerProps) => {
  const [logs, setLogs] = useState<DailyLog[]>([]);
  const [isLogging, setIsLogging] = useState(false);
  const [todayForm, setTodayForm] = useState<DailyLog>({
    date: new Date().toISOString().split('T')[0],
    weight: 70,
    water: 8,
    sleep: 7,
    exercise: false,
    meditation: false,
    dietFollowed: false,
    mood: 3,
  });

  useEffect(() => {
    const saved = localStorage.getItem(STORAGE_KEY);
    if (saved) {
      setLogs(JSON.parse(saved));
    } else {
      // Mock some initial data if empty
      const initial = [];
      const today = new Date();
      for (let i = 7; i > 0; i--) {
        const d = new Date(today);
        d.setDate(d.getDate() - i);
        initial.push({
          date: d.toISOString().split('T')[0],
          weight: 70 - Math.random() * 2,
          water: 6 + Math.floor(Math.random() * 4),
          sleep: 6 + Math.floor(Math.random() * 3),
          exercise: Math.random() > 0.4,
          meditation: Math.random() > 0.5,
          dietFollowed: Math.random() > 0.3,
          mood: 3 + Math.floor(Math.random() * 3),
        });
      }
      setLogs(initial);
      localStorage.setItem(STORAGE_KEY, JSON.stringify(initial));
    }
  }, []);

  const saveTodayLog = async () => {
    const newLogs = [...logs.filter(l => l.date !== todayForm.date), todayForm];
    setLogs(newLogs);
    localStorage.setItem(STORAGE_KEY, JSON.stringify(newLogs));
    setIsLogging(false);
    toast.success("Daily wellness stats logged!");

    // Check if email updates are enabled
    const settings = JSON.parse(localStorage.getItem('aura_vitality_settings') || '{}');
    const profile = JSON.parse(localStorage.getItem('aura_vitality_profile') || '{}');

    if (settings.emailUpdates && profile.email) {
      try {
        const streaks = {
          exercise: calculateStreak('exercise'),
          meditation: calculateStreak('meditation'),
          diet: calculateStreak('dietFollowed'),
        };

        const backendUrl = (import.meta as any).env?.VITE_BACKEND_URL || 'http://localhost:8000';
        await fetch(`${backendUrl}/api/v1/notifications/send-report`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            email: profile.email,
            streak_data: streaks,
            daily_log: todayForm
          })
        });
        toast.info(`Wellness report sent to ${profile.email}`);
      } catch (e) {
        console.error("Failed to send email report", e);
      }
    }
  };

  const currentDay = Math.max(1, logs.length);
  const completionPercentage = Math.round((currentDay / programDays) * 100);

  const calculateStreak = (key: keyof DailyLog) => {
    let streak = 0;
    const sorted = [...logs].sort((a, b) => b.date.localeCompare(a.date));
    for (const log of sorted) {
      if (log[key]) streak++;
      else break;
    }
    return streak;
  };

  const streaks = {
    exercise: calculateStreak('exercise'),
    meditation: calculateStreak('meditation'),
    diet: calculateStreak('dietFollowed'),
  };

  const chartData = [...logs].sort((a, b) => a.date.localeCompare(b.date)).slice(-7).map(log => ({
    date: new Date(log.date).toLocaleDateString('en', { weekday: 'short' }),
    weight: log.weight,
    water: log.water,
    sleep: log.sleep,
  }));

  const todayLog = logs.find(l => l.date === new Date().toISOString().split('T')[0]) || todayForm;

  return (
    <div className="space-y-6">
      {/* Header with Log Action */}
      <div className="flex items-center justify-between">
        <h3 className="font-display text-xl text-foreground">Wellness Journey</h3>
        <button
          onClick={() => setIsLogging(true)}
          className="flex items-center gap-2 px-4 py-2 rounded-xl bg-primary text-white text-sm font-bold shadow-lg shadow-primary/20 hover:scale-105 transition-transform"
        >
          <Plus className="w-4 h-4" /> Log Daily Stats
        </button>
      </div>

      {/* Progress Overview */}
      <div className="glass-card p-6 rounded-2xl">
        <div className="flex items-center justify-between mb-4">
          <div>
            <h3 className="font-display text-xl text-foreground">Day {currentDay} of {programDays}</h3>
            <p className="text-sm text-muted-foreground">Path to Holistic Balance</p>
          </div>
          <div className="text-right">
            <p className="text-3xl font-display text-primary">{completionPercentage}%</p>
            <p className="text-xs text-muted-foreground">Complete</p>
          </div>
        </div>
        <div className="h-3 bg-muted rounded-full overflow-hidden">
          <motion.div
            initial={{ width: 0 }}
            animate={{ width: `${completionPercentage}%` }}
            className="h-full bg-gradient-to-r from-saffron to-sacred-gold"
          />
        </div>
      </div>

      {/* Streaks */}
      <div className="grid grid-cols-3 gap-4">
        {[
          { label: 'Exercise', value: streaks.exercise, icon: Dumbbell, color: 'text-saffron' },
          { label: 'Meditation', value: streaks.meditation, icon: Moon, color: 'text-lotus' },
          { label: 'Diet', value: streaks.diet, icon: Apple, color: 'text-herbal' },
        ].map((streak, i) => (
          <motion.div
            key={streak.label}
            className="glass-card p-4 rounded-3xl text-center border-border/40"
          >
            <streak.icon className={`w-6 h-6 ${streak.color} mx-auto mb-2`} />
            <p className="text-3xl font-display text-foreground">{streak.value}</p>
            <p className="text-[10px] uppercase tracking-widest text-muted-foreground font-bold">{streak.label} Streak</p>
          </motion.div>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Weekly Stats Chart */}
        <div className="glass-card p-6 rounded-3xl border-border/40">
          <h4 className="font-display text-lg text-foreground mb-6 flex items-center gap-2">
            <TrendingUp className="w-5 h-5 text-primary" />
            Weight Trend
          </h4>
          <div className="h-56">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="hsl(var(--muted)/0.3)" />
                <XAxis dataKey="date" stroke="hsl(var(--muted-foreground))" fontSize={10} axisLine={false} tickLine={false} />
                <YAxis stroke="hsl(var(--muted-foreground))" fontSize={10} axisLine={false} tickLine={false} domain={['dataMin - 1', 'dataMax + 1']} />
                <Tooltip
                  contentStyle={{ backgroundColor: 'hsl(var(--background))', border: '1px solid hsl(var(--border))', borderRadius: '12px' }}
                  itemStyle={{ fontSize: '12px' }}
                />
                <Line type="monotone" dataKey="weight" stroke="hsl(var(--primary))" strokeWidth={3} dot={{ r: 4, fill: 'hsl(var(--primary))' }} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Daily Checklist Snapshot */}
        <div className="glass-card p-6 rounded-3xl border-border/40">
          <h4 className="font-display text-lg text-foreground mb-6 flex items-center gap-2">
            <CheckCircle2 className="w-5 h-5 text-herbal" />
            Today's Rituals
          </h4>
          <div className="space-y-3">
            {[
              { label: 'Ayurvedic Diet', done: todayLog.dietFollowed },
              { label: 'Movement/Yoga', done: todayLog.exercise },
              { label: 'Meditation', done: todayLog.meditation },
              { label: 'Proper Hydration', done: todayLog.water >= 8 },
              { label: 'Sufficient Sleep', done: todayLog.sleep >= 7 }
            ].map(item => (
              <div key={item.label} className={`flex items-center justify-between p-4 rounded-2xl ${item.done ? 'bg-herbal/5 border border-herbal/20' : 'bg-muted/30 border border-transparent'}`}>
                <span className={`font-medium ${item.done ? 'text-herbal' : 'text-muted-foreground'}`}>{item.label}</span>
                {item.done ? <CheckCircle2 className="w-5 h-5 text-herbal" /> : <div className="w-5 h-5 rounded-full border-2 border-muted" />}
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Log Modal */}
      <AnimatePresence>
        {isLogging && (
          <div className="fixed inset-0 z-[100] flex items-center justify-center p-4 overflow-y-auto">
            <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} onClick={() => setIsLogging(false)} className="absolute inset-0 bg-black/60 backdrop-blur-md" />
            <motion.div initial={{ scale: 0.9, opacity: 0, y: 20 }} animate={{ scale: 1, opacity: 1, y: 0 }} exit={{ scale: 0.9, opacity: 0, y: 20 }} className="relative bg-background w-full max-w-lg rounded-[2.5rem] shadow-2xl p-8 space-y-6">
              <div className="flex items-center justify-between">
                <h3 className="font-display text-2xl">Log Wellness Stats</h3>
                <button onClick={() => setIsLogging(false)} className="p-2 hover:bg-secondary rounded-full"><X className="w-6 h-6" /></button>
              </div>

              <div className="space-y-4 max-h-[60vh] overflow-y-auto pr-2">
                <div className="grid grid-cols-2 gap-4">
                  <div className="space-y-1">
                    <label className="text-xs font-bold uppercase text-muted-foreground">Water (Glasses)</label>
                    <input type="number" value={todayForm.water} onChange={e => setTodayForm({ ...todayForm, water: Number(e.target.value) })} className="input-sacred w-full" />
                  </div>
                  <div className="space-y-1">
                    <label className="text-xs font-bold uppercase text-muted-foreground">Sleep (Hours)</label>
                    <input type="number" value={todayForm.sleep} onChange={e => setTodayForm({ ...todayForm, sleep: Number(e.target.value) })} className="input-sacred w-full" />
                  </div>
                  <div className="space-y-1">
                    <label className="text-xs font-bold uppercase text-muted-foreground">Weight (kg)</label>
                    <input type="number" value={todayForm.weight} onChange={e => setTodayForm({ ...todayForm, weight: Number(e.target.value) })} className="input-sacred w-full" />
                  </div>
                  <div className="space-y-1">
                    <label className="text-xs font-bold uppercase text-muted-foreground">Mood (1-5)</label>
                    <input type="number" min="1" max="5" value={todayForm.mood} onChange={e => setTodayForm({ ...todayForm, mood: Number(e.target.value) })} className="input-sacred w-full" />
                  </div>
                </div>

                <div className="space-y-3">
                  <label className="flex items-center justify-between p-4 rounded-2xl glass-card cursor-pointer">
                    <span className="font-medium">Did you exercise/yoga?</span>
                    <input type="checkbox" checked={todayForm.exercise} onChange={e => setTodayForm({ ...todayForm, exercise: e.target.checked })} className="w-5 h-5 accent-primary" />
                  </label>
                  <label className="flex items-center justify-between p-4 rounded-2xl glass-card cursor-pointer">
                    <span className="font-medium">Did you meditate?</span>
                    <input type="checkbox" checked={todayForm.meditation} onChange={e => setTodayForm({ ...todayForm, meditation: e.target.checked })} className="w-5 h-5 accent-primary" />
                  </label>
                  <label className="flex items-center justify-between p-4 rounded-2xl glass-card cursor-pointer">
                    <span className="font-medium">Did you follow your diet?</span>
                    <input type="checkbox" checked={todayForm.dietFollowed} onChange={e => setTodayForm({ ...todayForm, dietFollowed: e.target.checked })} className="w-5 h-5 accent-primary" />
                  </label>
                </div>
              </div>

              <button onClick={saveTodayLog} className="btn-sacred w-full py-4 flex items-center justify-center gap-2 shadow-xl shadow-primary/20">
                <Save className="w-5 h-5" /> Save Wellness Entry
              </button>
            </motion.div>
          </div>
        )}
      </AnimatePresence>
    </div>
  );
};

export default ProgressTracker;

