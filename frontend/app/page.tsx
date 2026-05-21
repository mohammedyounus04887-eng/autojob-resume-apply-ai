"use client";

import { useState } from "react";
import { motion } from "framer-motion";
import {
  Upload,
  Briefcase,
  Sparkles,
  ArrowRight,
  FileText,
  CheckCircle2,
  Target,
  Zap,
} from "lucide-react";

export default function Home() {
  const [resumeFile, setResumeFile] = useState<File | null>(null);
  const [targetRole, setTargetRole] = useState("");

  return (
    <main className="relative min-h-screen overflow-hidden bg-black text-white">
      
      {/* Background */}
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_top_left,#2563eb33,transparent_32%),radial-gradient(circle_at_bottom_right,#9333ea33,transparent_32%)]" />

      {/* Grid */}
      <div className="absolute inset-0 bg-[linear-gradient(rgba(255,255,255,0.035)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.035)_1px,transparent_1px)] bg-[size:50px_50px]" />

      {/* Navbar */}
      <nav className="relative z-20 flex items-center justify-between border-b border-white/10 px-8 py-6 backdrop-blur-xl">
        <h1 className="bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-3xl font-extrabold text-transparent">
          AutoJob AI
        </h1>

        <button className="rounded-xl border border-white/10 bg-white/5 px-5 py-2 text-sm font-medium backdrop-blur-xl transition hover:bg-white/10">
          AI Career Assistant
        </button>
      </nav>

      {/* Hero */}
      <section className="relative z-10 mx-auto flex min-h-[90vh] max-w-7xl flex-col items-center justify-center px-6 py-16 text-center">
        
        <motion.div
          initial={{ opacity: 0, y: 60 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 1 }}
        >
          <div className="mb-6 inline-flex items-center gap-2 rounded-full border border-purple-500/20 bg-purple-500/10 px-5 py-2 text-sm text-purple-300 backdrop-blur-xl">
            <Sparkles size={16} />
            AI Powered Resume Intelligence
          </div>

          <h1 className="max-w-6xl bg-gradient-to-r from-white via-blue-200 to-purple-300 bg-clip-text text-6xl font-black leading-tight text-transparent md:text-8xl">
            Land Your Dream Job
            <br />
            With AI Automation
          </h1>

          <p className="mx-auto mt-8 max-w-3xl text-lg leading-relaxed text-gray-400 md:text-2xl">
            Upload your resume, optimize ATS score, discover high-match jobs,
            generate tailored cover letters, and automate your career journey.
          </p>
        </motion.div>

        {/* Main Card */}
        <motion.div
          initial={{ opacity: 0, y: 70 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3, duration: 1 }}
          className="mt-16 w-full max-w-5xl rounded-3xl border border-white/10 bg-white/5 p-8 shadow-2xl shadow-purple-500/10 backdrop-blur-2xl"
        >
          <div className="grid gap-6 md:grid-cols-2">

            {/* Upload Card */}
            <label className="cursor-pointer rounded-2xl border border-dashed border-white/20 bg-black/30 p-8 transition hover:border-blue-400/50">
              
              <input
                type="file"
                accept="application/pdf"
                className="hidden"
                onChange={(e) => {
                  const file = e.target.files?.[0];
                  if (file) {
                    setResumeFile(file);
                  }
                }}
              />

              <div className="flex flex-col items-center justify-center text-center">
                
                <div className="rounded-2xl bg-blue-500/10 p-5">
                  {resumeFile ? (
                    <CheckCircle2 className="text-green-400" size={40} />
                  ) : (
                    <Upload className="text-blue-400" size={40} />
                  )}
                </div>

                <h2 className="mt-5 text-2xl font-bold">
                  {resumeFile ? "Resume Selected" : "Upload Resume"}
                </h2>

                <p className="mt-3 text-gray-400">
                  {resumeFile
                    ? resumeFile.name
                    : "Select your PDF resume"}
                </p>

                <button
                  type="button"
                  className="mt-6 rounded-2xl bg-gradient-to-r from-blue-500 to-purple-500 px-6 py-3 font-semibold transition hover:scale-105"
                >
                  {resumeFile ? "Change File" : "Choose File"}
                </button>
              </div>
            </label>

            {/* Role Card */}
            <div className="rounded-2xl border border-white/10 bg-black/30 p-8">
              
              <div className="flex items-center gap-3">
                <Briefcase className="text-purple-400" />
                <h2 className="text-2xl font-bold">
                  Target Role
                </h2>
              </div>

              <p className="mt-4 text-gray-400">
                Tell AI what role you are applying for.
              </p>

              <input
                type="text"
                value={targetRole}
                onChange={(e) => setTargetRole(e.target.value)}
                placeholder="Ex: AI Engineer, Data Scientist..."
                className="mt-6 w-full rounded-2xl border border-white/10 bg-white/5 px-5 py-4 text-white outline-none backdrop-blur-xl transition focus:border-purple-400"
              />

              <button className="mt-8 flex w-full items-center justify-center gap-2 rounded-2xl bg-white px-6 py-4 font-bold text-black transition hover:scale-[1.02]">
                Analyze Resume
                <ArrowRight size={18} />
              </button>
            </div>

          </div>
        </motion.div>

        {/* Feature Cards */}
        <section className="mt-14 grid w-full max-w-5xl gap-6 md:grid-cols-3">

          <div className="rounded-3xl border border-white/10 bg-white/[0.04] p-6 text-left backdrop-blur-xl">
            <FileText className="text-blue-300" size={30} />
            <h3 className="mt-5 text-xl font-bold">
              ATS Intelligence
            </h3>
            <p className="mt-3 text-sm leading-relaxed text-gray-400">
              Get a detailed ATS score with resume optimization insights.
            </p>
          </div>

          <div className="rounded-3xl border border-white/10 bg-white/[0.04] p-6 text-left backdrop-blur-xl">
            <Target className="text-purple-300" size={30} />
            <h3 className="mt-5 text-xl font-bold">
              Job Matching
            </h3>
            <p className="mt-3 text-sm leading-relaxed text-gray-400">
              Discover highly relevant AI-selected opportunities.
            </p>
          </div>

          <div className="rounded-3xl border border-white/10 bg-white/[0.04] p-6 text-left backdrop-blur-xl">
            <Zap className="text-pink-300" size={30} />
            <h3 className="mt-5 text-xl font-bold">
              Smart Automation
            </h3>
            <p className="mt-3 text-sm leading-relaxed text-gray-400">
              Generate tailored cover letters and automate applications.
            </p>
          </div>

        </section>
      </section>
    </main>
  );
}