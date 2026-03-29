'use client'

import { useState, useEffect } from 'react'

interface Props {
  search: string
  birthdayThisWeek: boolean
  hasFilters: boolean
  onSearchChange: (value: string) => void
  onBirthdayThisWeekChange: (value: boolean) => void
  onClear: () => void
}

export default function CustomerFilters({
  search,
  birthdayThisWeek,
  hasFilters,
  onSearchChange,
  onBirthdayThisWeekChange,
  onClear,
}: Props) {
  const [searchInput, setSearchInput] = useState(search)

  useEffect(() => { setSearchInput(search) }, [search])


  useEffect(() => {
    if (searchInput === search) return
    const timer = setTimeout(() => onSearchChange(searchInput), 400)
    return () => clearTimeout(timer)
  }, [searchInput])

  return (
    <div className="mb-4 flex flex-wrap gap-3 items-center">
      <input
        type="text"
        placeholder="Search by name…"
        value={searchInput}
        onChange={(e) => setSearchInput(e.target.value)}
        className="border border-gray-300 rounded-md px-3 py-2 text-sm w-60 bg-white focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
      />
      <label className="flex items-center gap-2 text-sm text-gray-600 cursor-pointer select-none">
        <input
          type="checkbox"
          checked={birthdayThisWeek}
          onChange={(e) => onBirthdayThisWeekChange(e.target.checked)}
          className="rounded border-gray-300 text-blue-600 focus:ring-blue-500"
        />
        Birthday this week
      </label>
    </div>
  )
}
