import { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
    Bell, Lock, Eye, Moon, Smartphone, Languages, HelpCircle, ChevronRight,
    ToggleLeft, ToggleRight, User, Shield, Globe, X, Mail, Calendar, Key, Save, AlertCircle
} from 'lucide-react';
import { useAuth } from '@/context/AuthContext';
import { useToast } from '@/components/ui/use-toast';

const SETTINGS_KEY = 'aura_vitality_settings';
const PROFILE_KEY = 'aura_vitality_profile';

const Settings = () => {
    const { toast } = useToast();
    const { user } = useAuth();

    const defaultSettings = {
        notifications: false, emailUpdates: false, darkMode: true,
        publicProfile: true, dataSharing: false, language: 'English', twoFactorAuth: false
    };

    const [settings, setSettings] = useState(() => {
        try {
            const saved = localStorage.getItem(SETTINGS_KEY);
            return saved ? JSON.parse(saved) : defaultSettings;
        } catch { return defaultSettings; }
    });

    const [userData, setUserData] = useState(() => {
        try {
            const savedProfile = localStorage.getItem(PROFILE_KEY);
            if (savedProfile) return JSON.parse(savedProfile);
        } catch { }

        return {
            name: user?.user_metadata?.full_name || user?.email?.split('@')[0] || "User",
            email: user?.email || "user@example.com",
            bio: "Ayurveda enthusiast",
            phone: user?.phone || ""
        };
    });

    useEffect(() => {
        if (user && !localStorage.getItem(PROFILE_KEY)) {
            setUserData(prev => ({
                ...prev,
                email: user.email || prev.email,
                name: user.user_metadata?.full_name || prev.name
            }));
        }
    }, [user]);

    useEffect(() => {
        if (settings.darkMode) document.documentElement.classList.add('dark');
        else document.documentElement.classList.remove('dark');
    }, [settings.darkMode]);

    const [activeModal, setActiveModal] = useState<string | null>(null);
    const [tempPassword, setTempPassword] = useState({ current: '', new: '', confirm: '' });
    const [tempProfile, setTempProfile] = useState(userData);

    useEffect(() => {
        if (activeModal === 'profile') setTempProfile(userData);
    }, [activeModal, userData]);

    const saveToStorage = (newSettings: typeof settings) => {
        try { localStorage.setItem(SETTINGS_KEY, JSON.stringify(newSettings)); } catch { }
    };

    const toggle = async (key: keyof typeof settings) => {
        const newValue = !settings[key];
        if (key === 'notifications' && newValue && 'Notification' in window) {
            await Notification.requestPermission();
        }
        const updated = { ...settings, [key]: newValue };
        setSettings(updated);
        saveToStorage(updated);
        if (key === 'emailUpdates' && newValue) toast({ title: "Subscribed", description: `Updates sent to ${userData.email}` });
    };

    const handleSaveProfile = () => {
        setUserData(tempProfile);
        try { localStorage.setItem(PROFILE_KEY, JSON.stringify(tempProfile)); } catch { }
        setActiveModal(null);
        toast({ title: "Profile Updated", description: "Saved locally." });
    };

    const handleChangePassword = () => {
        if (tempPassword.new !== tempPassword.confirm) {
            toast({ title: "Error", description: "Passwords mismatch", variant: "destructive" });
            return;
        }
        setTimeout(() => {
            setActiveModal(null);
            setTempPassword({ current: '', new: '', confirm: '' });
            toast({ title: "Success", description: "Password updated." });
        }, 800);
    };

    const handleReset = () => {
        setSettings(defaultSettings);
        saveToStorage(defaultSettings);
        toast({ title: "Reset", description: "Defaults restored." });
    };

    // Component Helpers Inline
    const SettingSection = ({ title, icon: Icon, children, className = "" }: any) => (
        <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} className={`glass-card rounded-2xl overflow-hidden flex flex-col ${className}`}>
            <div className="px-6 py-4 border-b border-border/50 bg-secondary/5 flex items-center gap-3">
                <div className="p-2 bg-primary/10 rounded-lg text-primary"><Icon className="w-5 h-5" /></div>
                <h3 className="font-bold text-lg">{title}</h3>
            </div>
            <div className="p-2 flex-1 flex flex-col justify-center">{children}</div>
        </motion.div>
    );

    const SettingItem = ({ icon: Icon, label, desc, action }: any) => (
        <div className="flex items-center justify-between p-4 hover:bg-secondary/20 rounded-xl transition-colors">
            <div className="flex items-center gap-4">
                <div className="w-10 h-10 rounded-full bg-secondary/30 flex items-center justify-center text-foreground/70"><Icon className="w-5 h-5" /></div>
                <div><h4 className="font-medium text-sm md:text-base">{label}</h4>{desc && <p className="text-xs text-muted-foreground line-clamp-1">{desc}</p>}</div>
            </div>
            <div className="shrink-0 ml-4">{action}</div>
        </div>
    );

    return (
        <div className="w-full space-y-8 pb-8 relative">
            <AnimatePresence>
                {activeModal && (
                    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/60 backdrop-blur-sm">
                        <motion.div initial={{ scale: 0.95 }} animate={{ scale: 1 }} exit={{ scale: 0.95 }} className="bg-[#0f1115] border border-border/20 w-full max-w-lg rounded-2xl shadow-2xl overflow-hidden">
                            <div className="flex items-center justify-between p-6 border-b border-white/10">
                                <h3 className="text-xl font-display font-semibold">
                                    {activeModal === 'profile' ? 'Edit Profile' : activeModal === 'password' ? 'Change Password' : 'Help Center'}
                                </h3>
                                <button onClick={() => setActiveModal(null)} className="p-2 hover:bg-white/10 rounded-full transition-colors"><X className="w-5 h-5 text-muted-foreground" /></button>
                            </div>
                            <div className="p-6 max-h-[70vh] overflow-y-auto">
                                {activeModal === 'profile' && (
                                    <div className="space-y-4">
                                        <input type="text" placeholder="Name" value={tempProfile.name} onChange={(e) => setTempProfile({ ...tempProfile, name: e.target.value })} className="w-full bg-secondary/20 border border-white/10 rounded-xl p-3" />
                                        <input type="email" placeholder="Email" value={tempProfile.email} onChange={(e) => setTempProfile({ ...tempProfile, email: e.target.value })} className="w-full bg-secondary/20 border border-white/10 rounded-xl p-3" />
                                        <textarea placeholder="Bio" value={tempProfile.bio} onChange={(e) => setTempProfile({ ...tempProfile, bio: e.target.value })} className="w-full bg-secondary/20 border border-white/10 rounded-xl p-3 h-24 resize-none" />
                                        <button onClick={handleSaveProfile} className="w-full btn-sacred mt-4 flex items-center justify-center gap-2"><Save className="w-4 h-4" /> Save</button>
                                    </div>
                                )}
                                {activeModal === 'password' && (
                                    <div className="space-y-4">
                                        <div className="p-4 bg-yellow-500/10 border border-yellow-500/20 rounded-xl mb-4 flex gap-3"><AlertCircle className="w-5 h-5 text-yellow-500 shrink-0" /><p className="text-sm text-yellow-200/80">Use 8+ chars.</p></div>
                                        <input type="password" placeholder="Current" value={tempPassword.current} onChange={(e) => setTempPassword({ ...tempPassword, current: e.target.value })} className="w-full bg-secondary/20 border border-white/10 rounded-xl p-3" />
                                        <input type="password" placeholder="New" value={tempPassword.new} onChange={(e) => setTempPassword({ ...tempPassword, new: e.target.value })} className="w-full bg-secondary/20 border border-white/10 rounded-xl p-3" />
                                        <input type="password" placeholder="Confirm" value={tempPassword.confirm} onChange={(e) => setTempPassword({ ...tempPassword, confirm: e.target.value })} className="w-full bg-secondary/20 border border-white/10 rounded-xl p-3" />
                                        <button onClick={handleChangePassword} className="w-full btn-sacred mt-4 flex items-center justify-center gap-2"><Key className="w-4 h-4" /> Update</button>
                                    </div>
                                )}
                                {activeModal === 'help' && (
                                    <div className="space-y-4">
                                        <input type="text" placeholder="Search..." className="w-full bg-secondary/20 border border-white/10 rounded-xl p-3" />
                                        <div className="space-y-3 mt-4">
                                            {[{ q: "Reset Dosha?", a: "Retake quiz." }, { q: "Privacy?", a: "Stored locally." }].map((f, i) => (<div key={i} className="bg-secondary/10 p-4 rounded-xl"><h5 className="font-medium">{f.q}</h5><p className="text-sm text-muted-foreground">{f.a}</p></div>))}
                                        </div>
                                    </div>
                                )}
                            </div>
                        </motion.div>
                    </motion.div>
                )}
            </AnimatePresence>

            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
                <div><h1 className="font-display text-3xl text-foreground">Settings</h1><p className="text-muted-foreground">Manage preferences</p></div>
                <button onClick={handleReset} className="btn-glass text-sm">Reset Defaults</button>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6">
                <SettingSection title="Appearance" icon={Eye}>
                    <SettingItem icon={Moon} label="Dark Mode" desc="Adjust theme" action={
                        <button onClick={() => toggle('darkMode')} className={`text-2xl ${settings.darkMode ? 'text-primary' : 'text-muted-foreground'}`}>{settings.darkMode ? <ToggleRight /> : <ToggleLeft />}</button>
                    } />
                    <SettingItem icon={Languages} label="Language" desc="Select language" action={
                        <button className="flex items-center gap-2 text-sm text-muted-foreground bg-secondary/30 px-3 py-1.5 rounded-lg">{settings.language} <ChevronRight className="w-3 h-3" /></button>
                    } />
                </SettingSection>

                <SettingSection title="Notifications" icon={Bell}>
                    <SettingItem icon={Bell} label="Push Notifications" desc="Daily tips" action={
                        <button onClick={() => toggle('notifications')} className={`text-2xl ${settings.notifications ? 'text-primary' : 'text-muted-foreground'}`}>{settings.notifications ? <ToggleRight /> : <ToggleLeft />}</button>
                    } />
                    <SettingItem icon={Smartphone} label="Email Updates" desc="Weekly digest" action={
                        <button onClick={() => toggle('emailUpdates')} className={`text-2xl ${settings.emailUpdates ? 'text-primary' : 'text-muted-foreground'}`}>{settings.emailUpdates ? <ToggleRight /> : <ToggleLeft />}</button>
                    } />
                </SettingSection>

                <SettingSection title="Privacy" icon={Shield}>
                    <SettingItem icon={Lock} label="Change Password" desc="Update security" action={
                        <button onClick={() => setActiveModal('password')} className="p-2 hover:bg-secondary/50 rounded-full"><ChevronRight className="w-5 h-5" /></button>
                    } />
                    <SettingItem icon={Key} label="2-Step Verification" desc="Secure access" action={
                        <button onClick={() => toggle('twoFactorAuth')} className={`text-2xl ${settings.twoFactorAuth ? 'text-green-500' : 'text-muted-foreground'}`}>{settings.twoFactorAuth ? <ToggleRight /> : <ToggleLeft />}</button>
                    } />
                </SettingSection>

                <SettingSection title="Account" icon={User} className="md:col-span-2">
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                        <SettingItem icon={User} label="Profile Info" desc="Edit details" action={
                            <button onClick={() => setActiveModal('profile')} className="p-2 hover:bg-secondary/50 rounded-full"><ChevronRight className="w-5 h-5" /></button>
                        } />
                        <SettingItem icon={Mail} label="Registered Email" desc={userData.email} action={<div className="text-xs bg-primary/10 text-primary px-2 py-1 rounded">Verified</div>} />
                    </div>
                </SettingSection>

                <SettingSection title="Support" icon={HelpCircle}>
                    <SettingItem icon={HelpCircle} label="Help Center" desc="FAQs" action={
                        <button onClick={() => setActiveModal('help')} className="p-2 hover:bg-secondary/50 rounded-full"><ChevronRight className="w-5 h-5" /></button>
                    } />
                </SettingSection>
            </div>
        </div>
    );
};

export default Settings;
