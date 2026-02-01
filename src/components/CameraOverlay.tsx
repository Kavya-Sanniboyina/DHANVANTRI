import React from 'react';
import { motion } from 'framer-motion';
import { Camera, AlertCircle, CheckCircle2 } from 'lucide-react';

interface CameraOverlayProps {
    type: 'skin' | 'eye' | 'tongue' | 'nail';
    isAnalyzing: boolean;
}

const CameraOverlay: React.FC<CameraOverlayProps> = ({ type, isAnalyzing }) => {
    const getOverlayConfig = () => {
        switch (type) {
            case 'skin':
                return {
                    shape: 'oval',
                    title: 'Skin Analysis',
                    instructions: [
                        'Position affected area in center',
                        'Ensure good natural lighting',
                        'Keep camera steady',
                        'Fill the oval frame'
                    ],
                    color: 'from-green-500/30 to-emerald-500/30',
                    borderColor: 'border-green-500'
                };
            case 'eye':
                return {
                    shape: 'eye',
                    title: 'Eye Analysis',
                    instructions: [
                        'Look directly at camera',
                        'Open eyes wide',
                        'Avoid shadows on face',
                        'Keep both eyes visible'
                    ],
                    color: 'from-blue-500/30 to-cyan-500/30',
                    borderColor: 'border-blue-500'
                };
            case 'tongue':
                return {
                    shape: 'oval',
                    title: 'Tongue Analysis',
                    instructions: [
                        'Stick tongue out fully',
                        'Face camera directly',
                        'Use bright lighting',
                        'Keep tongue centered'
                    ],
                    color: 'from-purple-500/30 to-pink-500/30',
                    borderColor: 'border-purple-500'
                };
            case 'nail':
                return {
                    shape: 'rectangle',
                    title: 'Nail Analysis',
                    instructions: [
                        'Show all fingernails clearly',
                        'Keep hand flat and steady',
                        'Ensure nails are in focus',
                        'Use natural lighting'
                    ],
                    color: 'from-amber-500/30 to-orange-500/30',
                    borderColor: 'border-amber-500'
                };
        }
    };

    const config = getOverlayConfig();

    const renderGuideShape = () => {
        const baseClasses = `absolute border-4 ${config.borderColor} border-dashed`;

        switch (config.shape) {
            case 'oval':
                return (
                    <motion.div
                        initial={{ scale: 0.8, opacity: 0 }}
                        animate={{ scale: 1, opacity: 1 }}
                        className={`${baseClasses} rounded-full`}
                        style={{
                            width: '60%',
                            height: '50%',
                            left: '20%',
                            top: '25%'
                        }}
                    >
                    </motion.div>
                );
            case 'eye':
                return (
                    <motion.div
                        initial={{ scale: 0.8, opacity: 0 }}
                        animate={{ scale: 1, opacity: 1 }}
                        className="absolute"
                        style={{
                            width: '70%',
                            height: '40%',
                            left: '15%',
                            top: '30%'
                        }}
                    >
                        {/* Two eye guides */}
                        <div className={`absolute ${baseClasses} rounded-full`} style={{ width: '35%', height: '80%', left: '5%', top: '10%' }}>
                        </div>
                        <div className={`absolute ${baseClasses} rounded-full`} style={{ width: '35%', height: '80%', right: '5%', top: '10%' }}>
                        </div>
                    </motion.div>
                );
            case 'rectangle':
                return (
                    <motion.div
                        initial={{ scale: 0.8, opacity: 0 }}
                        animate={{ scale: 1, opacity: 1 }}
                        className={`${baseClasses} rounded-2xl`}
                        style={{
                            width: '70%',
                            height: '45%',
                            left: '15%',
                            top: '27.5%'
                        }}
                    >
                    </motion.div>
                );
        }
    };

    return (
        <div className="absolute inset-0 pointer-events-none z-10">
            {/* Guide shape */}
            {renderGuideShape()}



            {/* Analyzing overlay */}
            {isAnalyzing && (
                <motion.div
                    initial={{ opacity: 0 }}
                    animate={{ opacity: 1 }}
                    className="absolute inset-0 bg-black/80 backdrop-blur-sm flex items-center justify-center"
                >
                    <div className="text-center">
                        <div className="w-16 h-16 border-4 border-white/20 border-t-white rounded-full animate-spin mx-auto mb-4" />
                        <p className="text-white font-medium text-lg">Analyzing {type}...</p>
                        <p className="text-white/60 text-sm mt-2">Please wait</p>
                    </div>
                </motion.div>
            )}
        </div>
    );
};

export default CameraOverlay;
