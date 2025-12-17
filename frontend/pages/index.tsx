"use client";

import React, { useEffect, useState } from "react";
import { ShaderCanvas, shaders } from "@/components/ui/astral-flare-shader";

export default function HomePage() {
  const [currentTime, setCurrentTime] = useState("");

  useEffect(() => {
    // Update time immediately and then every second
    const updateTime = () => {
      setCurrentTime(new Date().toISOString().replace('T', ' ▸ ').replace(/\.\d+Z$/, ''));
    };
    
    updateTime();
    const interval = setInterval(updateTime, 1000);
    
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="relative w-screen h-screen overflow-hidden bg-black">
      {/* Astral Flare Shader Background */}
      <ShaderCanvas
        fragmentShader={shaders.ASTRAL_FLARE}
        className="absolute inset-0"
        style={{ zIndex: 0 }}
      />

      {/* Main content overlay */}
      <div className="absolute inset-0 z-10 flex flex-col items-center justify-center pointer-events-none px-4">
        <div className="text-center">
          <h1 className="font-bold leading-none text-white mb-2"
              style={{ 
                fontSize: 'clamp(2rem, 8vw, 5rem)',
                letterSpacing: '-0.02em',
              }}>
            CYBERKHANA
          </h1>

          <h2 className="font-normal text-white/90"
              style={{ 
                fontSize: 'clamp(1rem, 2.5vw, 1.5rem)',
                letterSpacing: '0.01em',
              }}>
            Time Travel Machine
          </h2>
        </div>
      </div>
    </div>
  );
}
