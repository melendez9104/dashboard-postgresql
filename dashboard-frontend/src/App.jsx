import { useState, useEffect } from 'react'
import { Button } from '@/components/ui/button.jsx'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Input } from '@/components/ui/input.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import { 
  Database, 
  Table, 
  Search, 
  Download, 
  Moon, 
  Sun, 
  Menu,
  ChevronDown,
  Filter,
  ArrowUpDown,
  RefreshCw,
  FileText,
  FileSpreadsheet
} from 'lucide-react'
import './App.css'

const API_BASE_URL = '/api/dashboard'

function App() {
  const [darkMode, setDarkMode] = useState(false)
  const [sidebarOpen, setSidebarOpen] = useState(true)
  const [tables, setTables] = useState([])
  const [selectedTable, setSelectedTable] = useState(null)
  const [tableData, setTableData] = useState(null)
  const [loading, setLoading] = useState(false)
  const [searchTerm, setSearchTerm] = useState('')
  const [currentPage, setCurrentPage] = useState(1)
  const [sortColumn, setSortColumn] = useState(null)
  const [sortDirection, setSortDirection] = useState('asc')
  const [dropdownOpen, setDropdownOpen] = useState(false)

  // Cargar tablas al iniciar
  useEffect(() => {
    fetchTables()
  }, [])

  // Aplicar tema oscuro
  useEffect(() => {
    if (darkMode) {
      document.documentElement.classList.add('dark')
    } else {
      document.documentElement.classList.remove('dark')
    }
  }, [darkMode])

  // Cargar datos cuando cambia la tabla seleccionada o los filtros
  useEffect(() => {
    if (selectedTable) {
      fetchTableData()
    }
  }, [selectedTable, currentPage, searchTerm, sortColumn, sortDirection])

  const fetchTables = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/tables`)
      const data = await response.json()
      if (data.success) {
        setTables(data.tables)
      }
    } catch (error) {
      console.error('Error fetching tables:', error)
    }
  }

  const fetchTableData = async () => {
    if (!selectedTable) return
    
    setLoading(true)
    try {
      const params = new URLSearchParams({
        page: currentPage,
        per_page: 20,
        ...(searchTerm && { search: searchTerm }),
        ...(sortColumn && { sort_column: sortColumn, sort_direction: sortDirection })
      })
      
      const response = await fetch(`${API_BASE_URL}/tables/${selectedTable}/data?${params}`)
      const data = await response.json()
      if (data.success) {
        setTableData(data)
      }
    } catch (error) {
      console.error('Error fetching table data:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleTableSelect = (tableName) => {
    setSelectedTable(tableName)
    setCurrentPage(1)
    setSearchTerm('')
    setSortColumn(null)
    setSortDirection('asc')
    setDropdownOpen(false)
  }

  const handleSort = (columnName) => {
    if (sortColumn === columnName) {
      setSortDirection(sortDirection === 'asc' ? 'desc' : 'asc')
    } else {
      setSortColumn(columnName)
      setSortDirection('asc')
    }
    setCurrentPage(1)
  }

  const handleSearch = (e) => {
    setSearchTerm(e.target.value)
    setCurrentPage(1)
  }

  const exportData = async (format) => {
    if (!selectedTable) return
    
    try {
      const response = await fetch(`${API_BASE_URL}/tables/${selectedTable}/export/${format}`)
      if (response.ok) {
        const blob = await response.blob()
        const url = window.URL.createObjectURL(blob)
        const a = document.createElement('a')
        a.href = url
        a.download = `${selectedTable}.${format === 'csv' ? 'csv' : 'xlsx'}`
        document.body.appendChild(a)
        a.click()
        window.URL.revokeObjectURL(url)
        document.body.removeChild(a)
      }
    } catch (error) {
      console.error('Error exporting data:', error)
    }
  }

  const formatCellValue = (value) => {
    if (value === null || value === undefined) return '-'
    if (typeof value === 'boolean') return value ? 'Sí' : 'No'
    if (typeof value === 'string' && value.includes('T') && value.includes('Z')) {
      return new Date(value).toLocaleString('es-ES')
    }
    return String(value)
  }

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <header className="border-b bg-card/50 backdrop-blur supports-[backdrop-filter]:bg-card/50">
        <div className="flex h-16 items-center px-4 gap-4">
          <Button
            variant="ghost"
            size="icon"
            onClick={() => setSidebarOpen(!sidebarOpen)}
            className="md:hidden"
          >
            <Menu className="h-5 w-5" />
          </Button>
          
          <div className="flex items-center gap-2">
            <Database className="h-6 w-6 text-primary" />
            <h1 className="text-xl font-bold">Dashboard PostgreSQL</h1>
          </div>
          
          <div className="flex-1" />
          
          <Button
            variant="ghost"
            size="icon"
            onClick={() => setDarkMode(!darkMode)}
          >
            {darkMode ? <Sun className="h-5 w-5" /> : <Moon className="h-5 w-5" />}
          </Button>
        </div>
      </header>

      <div className="flex">
        {/* Sidebar */}
        <aside className={`${sidebarOpen ? 'w-64' : 'w-0'} transition-all duration-300 overflow-hidden border-r bg-card/30`}>
          <div className="p-4">
            <div className="relative">
              <Button
                variant="outline"
                className="w-full justify-between"
                onClick={() => setDropdownOpen(!dropdownOpen)}
              >
                <div className="flex items-center gap-2">
                  <Table className="h-4 w-4" />
                  {selectedTable || 'Seleccionar tabla'}
                </div>
                <ChevronDown className={`h-4 w-4 transition-transform ${dropdownOpen ? 'rotate-180' : ''}`} />
              </Button>
              
              {dropdownOpen && (
                <div className="absolute top-full left-0 right-0 mt-1 bg-popover border rounded-md shadow-lg z-50">
                  <div className="p-2">
                    <div className="text-sm font-medium text-muted-foreground mb-2 px-2">
                      Tablas disponibles ({tables.length})
                    </div>
                    {tables.map((table) => (
                      <Button
                        key={table}
                        variant="ghost"
                        className="w-full justify-start"
                        onClick={() => handleTableSelect(table)}
                      >
                        <Table className="h-4 w-4 mr-2" />
                        {table}
                      </Button>
                    ))}
                  </div>
                </div>
              )}
            </div>
            
            {selectedTable && (
              <div className="mt-4">
                <Badge variant="secondary" className="mb-2">
                  Tabla activa: {selectedTable}
                </Badge>
                {tableData && (
                  <div className="text-sm text-muted-foreground">
                    Total de registros: {tableData.total}
                  </div>
                )}
              </div>
            )}
          </div>
        </aside>

        {/* Main Content */}
        <main className="flex-1 p-6">
          {!selectedTable ? (
            <Card className="max-w-2xl mx-auto">
              <CardHeader className="text-center">
                <CardTitle className="flex items-center justify-center gap-2">
                  <Database className="h-6 w-6" />
                  Bienvenido al Dashboard PostgreSQL
                </CardTitle>
                <CardDescription>
                  Selecciona una tabla del menú lateral para comenzar a explorar tus datos
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="grid grid-cols-2 gap-4 text-center">
                  <div className="p-4 border rounded-lg">
                    <div className="text-2xl font-bold text-primary">{tables.length}</div>
                    <div className="text-sm text-muted-foreground">Tablas disponibles</div>
                  </div>
                  <div className="p-4 border rounded-lg">
                    <div className="text-2xl font-bold text-primary">∞</div>
                    <div className="text-sm text-muted-foreground">Registros totales</div>
                  </div>
                </div>
              </CardContent>
            </Card>
          ) : (
            <div className="space-y-6">
              {/* Controls */}
              <div className="flex flex-col sm:flex-row gap-4 items-start sm:items-center justify-between">
                <div className="flex items-center gap-2">
                  <div className="relative">
                    <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-muted-foreground" />
                    <Input
                      placeholder="Buscar en la tabla..."
                      value={searchTerm}
                      onChange={handleSearch}
                      className="pl-10 w-64"
                    />
                  </div>
                  <Button
                    variant="outline"
                    size="icon"
                    onClick={fetchTableData}
                    disabled={loading}
                  >
                    <RefreshCw className={`h-4 w-4 ${loading ? 'animate-spin' : ''}`} />
                  </Button>
                </div>
                
                <div className="flex gap-2">
                  <Button
                    variant="outline"
                    size="sm"
                    onClick={() => exportData('csv')}
                  >
                    <FileText className="h-4 w-4 mr-2" />
                    CSV
                  </Button>
                  <Button
                    variant="outline"
                    size="sm"
                    onClick={() => exportData('excel')}
                  >
                    <FileSpreadsheet className="h-4 w-4 mr-2" />
                    Excel
                  </Button>
                </div>
              </div>

              {/* Data Table */}
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Table className="h-5 w-5" />
                    {selectedTable}
                  </CardTitle>
                  {tableData && (
                    <CardDescription>
                      Mostrando {tableData.data.length} de {tableData.total} registros
                      {searchTerm && ` (filtrado por "${searchTerm}")`}
                    </CardDescription>
                  )}
                </CardHeader>
                <CardContent>
                  {loading ? (
                    <div className="flex items-center justify-center py-8">
                      <RefreshCw className="h-6 w-6 animate-spin mr-2" />
                      Cargando datos...
                    </div>
                  ) : tableData && tableData.data.length > 0 ? (
                    <div className="overflow-x-auto">
                      <table className="w-full border-collapse">
                        <thead>
                          <tr className="border-b">
                            {tableData.columns.map((column) => (
                              <th
                                key={column.column_name}
                                className="text-left p-3 font-medium cursor-pointer hover:bg-muted/50 transition-colors"
                                onClick={() => handleSort(column.column_name)}
                              >
                                <div className="flex items-center gap-2">
                                  {column.column_name}
                                  <ArrowUpDown className="h-3 w-3 opacity-50" />
                                  {sortColumn === column.column_name && (
                                    <span className="text-xs">
                                      {sortDirection === 'asc' ? '↑' : '↓'}
                                    </span>
                                  )}
                                </div>
                              </th>
                            ))}
                          </tr>
                        </thead>
                        <tbody>
                          {tableData.data.map((row, index) => (
                            <tr key={index} className="border-b hover:bg-muted/30 transition-colors">
                              {tableData.columns.map((column) => (
                                <td key={column.column_name} className="p-3">
                                  {formatCellValue(row[column.column_name])}
                                </td>
                              ))}
                            </tr>
                          ))}
                        </tbody>
                      </table>
                    </div>
                  ) : (
                    <div className="text-center py-8 text-muted-foreground">
                      No se encontraron datos
                    </div>
                  )}
                </CardContent>
              </Card>

              {/* Pagination */}
              {tableData && tableData.total_pages > 1 && (
                <div className="flex items-center justify-center gap-2">
                  <Button
                    variant="outline"
                    size="sm"
                    onClick={() => setCurrentPage(Math.max(1, currentPage - 1))}
                    disabled={currentPage === 1}
                  >
                    Anterior
                  </Button>
                  <span className="text-sm text-muted-foreground">
                    Página {currentPage} de {tableData.total_pages}
                  </span>
                  <Button
                    variant="outline"
                    size="sm"
                    onClick={() => setCurrentPage(Math.min(tableData.total_pages, currentPage + 1))}
                    disabled={currentPage === tableData.total_pages}
                  >
                    Siguiente
                  </Button>
                </div>
              )}
            </div>
          )}
        </main>
      </div>
    </div>
  )
}

export default App

