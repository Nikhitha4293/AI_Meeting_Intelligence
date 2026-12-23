function SearchBar({ search, setSearch }) {

    return (

        <div
            className="container mt-4"
        >

            <input

                className="form-control"

                placeholder="Search Meeting..."

                value={search}

                onChange={(e)=>setSearch(e.target.value)}

            />

        </div>

    );

}

export default SearchBar;